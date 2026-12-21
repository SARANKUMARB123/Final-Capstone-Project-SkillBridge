from contextlib import contextmanager
from datetime import UTC, datetime
from uuid import uuid4

from dao import rules
from dao.activity_dao import ActivityDAO
from dao.catalog import MASTERS, TABLES, master_data, table_for
from dao.learning_service import LearningService

from entity import CourseSkill, RoleSkill

from exception.errors import (
    ConflictError,
    CourseFullError,
    InvalidInputError,
    RecordNotFoundError
)

from util.db_connection import DBConnection
from util.scripts import batches


REPORTS = batches("03_reports.sql")[-3:]


def results(cur):

    columns = [d[0] for d in cur.description]

    return [
        dict(zip(columns, row))
        for row in cur.fetchall()
    ]


class LearningServiceImpl(LearningService):

    connection = None

    def __init__(self, settings, actor):

        self.settings = settings
        self.actor = rules.label(actor)
        self.activity = ActivityDAO(settings)
        self.warning = ""

    # Transaction and activity logging
    @contextmanager
    def _operation(self, operation, record_id, **details):

        self.warning = ""

        event = {
            "_id": str(uuid4()),
            "operation": operation,
            "record_id": record_id,
            "actor": self.actor,
            "timestamp": datetime.now(UTC).isoformat(),
            "details": details
        }

        with DBConnection.transaction(self.settings) as cur:

            type(self).connection = DBConnection.get_connection(
                self.settings
            )

            try:
                yield cur, event
                self.activity.queue(cur, event)

            finally:
                type(self).connection = None

        self.warning = self.activity.try_flush()

    @staticmethod
    def _require(cur, kind, record_id, lock=False):

        rules.positive(record_id)
        t = table_for(kind, MASTERS)

        hint = "WITH (UPDLOCK,HOLDLOCK)" if lock else ""

        row = cur.execute(
            f"SELECT {','.join(t.fields)} "
            f"FROM dbo.{t.name} {hint} WHERE {t.key}=?",
            record_id
        ).fetchone()

        if row is None:
            raise RecordNotFoundError(
                f"{kind.title()} {record_id} was not found."
            )

        return t.model(*row)

    # Read records
    def list_records(self, kind):

        t = table_for(kind)

        order = (
            t.key if kind in MASTERS or kind == "enrolment"
            else f"{t.key},skill_id"
        )

        with self._operation("list_" + kind, 0) as (cur, event):

            rows = cur.execute(
                f"SELECT {','.join(t.fields)} "
                f"FROM dbo.{t.name} ORDER BY {order}"
            ).fetchall()

            event["details"]["rows"] = len(rows)

            return [t.model(*row) for row in rows]

    # Create and update master records
    def save(self, item):

        kind, key, values = master_data(item)
        t = MASTERS[kind]

        if type(key) is not int or key < 0:
            raise InvalidInputError(
                "Choose zero for a new record or "
                "an existing positive ID."
            )

        action = "update_" if key else "create_"

        with self._operation(action + kind, key) as (cur, event):

            if kind == "employee":
                self._require(cur, "role", item.role_id)

            fields = t.fields[1:]

            if key:

                self._require(cur, kind, key, True)

                if kind == "course":
                    rules.check_capacity(
                        self._used(cur, key),
                        item.capacity
                    )

                assignments = ",".join(
                    f"{f}=?" for f in fields
                )

                cur.execute(
                    f"UPDATE dbo.{t.name} SET {assignments} "
                    f"WHERE {t.key}=?",
                    *values,
                    key
                )

                if kind == "course":
                    event["details"]["promoted"] = self._promote(
                        cur, key, item.capacity
                    )

            else:

                marks = ",".join("?" for _ in fields)

                sql = (
                    f"INSERT INTO dbo.{t.name} "
                    f"({','.join(fields)}) "
                    f"OUTPUT INSERTED.{t.key} "
                    f"VALUES ({marks})"
                )

                key = cur.execute(sql, *values).fetchone()[0]

                event["record_id"] = key

            event["details"]["fields"] = list(fields)

            return key

    # Delete master records
    def delete(self, kind, record_id):

        t = table_for(kind, MASTERS)

        with self._operation(
            "delete_" + kind, record_id
        ) as (cur, _):

            self._require(cur, kind, record_id, True)

            cur.execute(
                f"DELETE FROM dbo.{t.name} WHERE {t.key}=?",
                record_id
            )

    # Role and course skill mapping
    def map_skill(self, link):

        if isinstance(link, RoleSkill):

            self._write_level(
                "requirement", "role",
                link.role_id,
                link.skill_id,
                link.required_level
            )

        elif isinstance(link, CourseSkill):

            self._write_level(
                "mapping", "course",
                link.course_id,
                link.skill_id,
                link.improvement_level
            )

        else:
            raise InvalidInputError(
                "Select a course or role mapping."
            )

    # Employee skill assessment
    def assess(self, assessment):

        self._write_level(
            "assessment", "employee",
            assessment.employee_id,
            assessment.skill_id,
            assessment.current_level
        )

    def _write_level(self, kind, parent, key, skill_id, value):

        rules.level(value)

        t = TABLES[kind]
        field = t.fields[2]

        with self._operation(
            "save_" + kind,
            key,
            skill_id=skill_id,
            level=value
        ) as (cur, event):

            self._require(cur, parent, key, True)
            self._require(cur, "skill", skill_id)

            row = cur.execute(
                f"SELECT {field} FROM dbo.{t.name} "
                "WITH (UPDLOCK,HOLDLOCK) "
                f"WHERE {t.key}=? AND skill_id=?",
                key,
                skill_id
            ).fetchone()

            old = row[0] if row else None

            event["details"]["previous"] = old

            if kind == "assessment":
                rules.check_assessment(old, value)

            self._store_level(
                cur, t, key, skill_id, old, value
            )

    @staticmethod
    def _store_level(cur, t, key, skill_id, old, value):

        if old is None:

            cur.execute(
                f"INSERT INTO dbo.{t.name} "
                f"({','.join(t.fields)}) VALUES (?,?,?)",
                key,
                skill_id,
                value
            )

        else:

            cur.execute(
                f"UPDATE dbo.{t.name} "
                f"SET {t.fields[2]}=? "
                f"WHERE {t.key}=? AND skill_id=?",
                value,
                key,
                skill_id
            )

    # Remove role or course skill mapping
    def unmap_skill(self, kind, record_id, skill_id):

        if kind not in ("requirement", "mapping"):
            raise InvalidInputError(
                "Only role or course mappings can be removed."
            )

        t = TABLES[kind]

        with self._operation(
            "remove_" + kind,
            record_id,
            skill_id=skill_id
        ) as (cur, _):

            self._require(
                cur,
                "course" if kind == "mapping" else "role",
                record_id,
                True
            )

            self._require(cur, "skill", skill_id)

            cur.execute(
                f"DELETE FROM dbo.{t.name} "
                f"WHERE {t.key}=? AND skill_id=?",
                record_id,
                skill_id
            )

            if cur.rowcount == 0:
                raise RecordNotFoundError(
                    "Mapping was not found."
                )

            if (
                kind == "mapping"
                and cur.execute(
                    "SELECT COUNT(*) FROM dbo.enrolments "
                    "WHERE course_id=? "
                    "AND status IN ('Enrolled','Waitlisted')",
                    record_id
                ).fetchone()[0]
                and not self._targets(cur, record_id)
            ):
                raise ConflictError(
                    "An active course must keep at least "
                    "one mapped skill."
                )

    # Skill-gap analysis
    def gap(self, employee_id, role_id):

        with self._operation(
            "skill_gap", employee_id, role_id=role_id
        ) as (cur, event):

            self._require(cur, "employee", employee_id)
            self._require(cur, "role", role_id)

            cur.execute(
                """
                SELECT s.skill_id, s.skill_name,
                    COALESCE(es.current_level,0) AS current_level,
                    rs.required_level,
                    CASE
                        WHEN rs.required_level >
                            COALESCE(es.current_level,0)
                        THEN rs.required_level -
                            COALESCE(es.current_level,0)
                        ELSE 0
                    END AS gap
                FROM dbo.role_skills rs
                JOIN dbo.skills s
                    ON s.skill_id=rs.skill_id
                LEFT JOIN dbo.employee_skills es
                    ON es.skill_id=rs.skill_id
                    AND es.employee_id=?
                WHERE rs.role_id=?
                ORDER BY s.skill_id
                """,
                employee_id,
                role_id
            )

            rows = results(cur)

            event["details"]["score"] = sum(
                r["gap"] for r in rows
            )

            return rows

    # Reports
    def report(self, number):

        if type(number) is not int or number not in (1, 2, 3):
            raise InvalidInputError("Choose report 1, 2 or 3.")

        with self._operation(
            f"report_R{number}", number
        ) as (cur, event):

            rows = results(cur.execute(REPORTS[number - 1]))

            event["details"]["rows"] = len(rows)

            return rows

    @staticmethod
    def _targets(cur, course_id):

        return cur.execute(
            "SELECT skill_id,improvement_level "
            "FROM dbo.course_skills "
            "WHERE course_id=? ORDER BY skill_id",
            course_id
        ).fetchall()

    @staticmethod
    def _used(cur, course_id):

        return cur.execute(
            "SELECT COUNT(*) FROM dbo.enrolments "
            "WHERE course_id=? AND status='Enrolled'",
            course_id
        ).fetchone()[0]

    @staticmethod
    def _request(cur, employee_id, course_id):

        return cur.execute(
            "SELECT enrolment_id,status FROM dbo.enrolments "
            "WHERE employee_id=? AND course_id=?",
            employee_id,
            course_id
        ).fetchone()

    # Course enrolment and waitlist
    def enrol(self, employee_id, course_id):

        notice = None

        with self._operation(
            "enrol", employee_id, course_id=course_id
        ) as (cur, event):

            course = self._require(
                cur, "course", course_id, True
            )

            self._require(cur, "employee", employee_id)

            rules.check_duplicate(
                self._request(
                    cur, employee_id, course_id
                ) is not None
            )

            if not self._targets(cur, course_id):
                raise ConflictError(
                    "Map at least one skill before opening this course."
                )

            event["details"]["promoted"] = self._promote(
                cur, course_id, course.capacity
            )

            try:
                rules.check_seat(
                    self._used(cur, course_id),
                    course.capacity
                )

                status = "Enrolled"

            except CourseFullError as exc:
                status, notice = "Waitlisted", exc

                event["operation"] = "waitlist"

            key = cur.execute(
                "INSERT INTO dbo.enrolments "
                "(employee_id,course_id,status) "
                "OUTPUT INSERTED.enrolment_id VALUES (?,?,?)",
                employee_id,
                course_id,
                status
            ).fetchone()[0]

            event["details"].update(
                enrolment_id=key,
                status=status
            )

        # Waitlist is committed before showing the notice.
        if notice:
            raise notice

        return status

    # Automatic FIFO waitlist promotion
    def _promote(self, cur, course_id, capacity):

        free = capacity - self._used(cur, course_id)

        if free <= 0:
            return []

        rows = cur.execute(
            "SELECT TOP (?) enrolment_id,employee_id "
            "FROM dbo.enrolments "
            "WHERE course_id=? AND status='Waitlisted' "
            "ORDER BY enrolment_id",
            free,
            course_id
        ).fetchall()

        for key, _ in rows:

            rules.check_transition("Waitlisted", "Enrolled")

            cur.execute(
                "UPDATE dbo.enrolments SET status='Enrolled' "
                "WHERE enrolment_id=?",
                key
            )

        return [row[1] for row in rows]

    # Award skills after course completion
    def _award_skills(self, cur, employee_id, course_id):

        targets = self._targets(cur, course_id)

        if not targets:
            raise ConflictError(
                "Course has no skills. Add a mapping before completion."
            )

        changes = []

        for skill_id, target in targets:

            row = cur.execute(
                "SELECT current_level "
                "FROM dbo.employee_skills "
                "WITH (UPDLOCK,HOLDLOCK) "
                "WHERE employee_id=? AND skill_id=?",
                employee_id,
                skill_id
            ).fetchone()

            old = row[0] if row else None

            new = rules.earned_level(old, target)

            if old != new:

                self._store_level(
                    cur,
                    TABLES["assessment"],
                    employee_id,
                    skill_id,
                    old,
                    new
                )

                changes.append({
                    "skill_id": skill_id,
                    "before": old,
                    "after": new
                })

        return changes

    # Completion and dropping a course
    def _finish(self, employee_id, course_id, status):

        action = (
            "complete" if status == "Completed" else "drop"
        )

        with self._operation(
            action, employee_id, course_id=course_id
        ) as (cur, event):

            course = self._require(
                cur, "course", course_id, True
            )

            self._require(
                cur, "employee", employee_id, True
            )

            row = self._request(
                cur, employee_id, course_id
            )

            if not row:
                raise RecordNotFoundError(
                    "No enrolment exists for this employee and course."
                )

            key, old = row

            rules.check_transition(old, status)

            cur.execute(
                "UPDATE dbo.enrolments SET status=?, "
                "completion_date=CASE WHEN ?='Completed' "
                "THEN SYSDATETIME() ELSE NULL END "
                "WHERE enrolment_id=?",
                status,
                status,
                key
            )

            changes = (
                self._award_skills(cur, employee_id, course_id)
                if status == "Completed"
                else []
            )

            promoted = self._promote(
                cur, course_id, course.capacity
            )

            event["details"].update(
                enrolment_id=key,
                previous=old,
                status=status,
                changes=changes,
                promoted=promoted
            )

            return event["details"]

    def complete(self, employee_id, course_id):

        return self._finish(
            employee_id, course_id, "Completed"
        )

    def drop(self, employee_id, course_id):

        return self._finish(
            employee_id, course_id, "Dropped"
        )
from contextlib import closing
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from unittest import TestCase, main
from unittest.mock import patch
from uuid import uuid4

import pyodbc

from dao.learning_service_impl import LearningServiceImpl

from entity import (
    Course, CourseSkill, Employee, EmployeeSkill,
    Role, RoleSkill, Skill
)

from exception.errors import (
    ConflictError,
    CourseFullError,
    DatabaseError,
    DuplicateEnrolmentError,
    InvalidLevelError,
    InvalidTransitionError,
    RecordNotFoundError,
    SkillIncreaseError
)

from util.db_connection import DBConnection, MongoConnection
from util.property_reader import PropertyReader
from util.scripts import batches, install


class DatabaseTests(TestCase):

    @classmethod
    def setUpClass(cls):

        settings = PropertyReader()

        cls.name = "SkillBridgeTest_" + uuid4().hex

        settings.database = settings.mongo_name = cls.name

        cls.settings = settings

        install(settings)

        cls.addClassCleanup(cls.remove_databases)

        cls.service = LearningServiceImpl(
            settings, "Test manager"
        )

    @classmethod
    def remove_databases(cls):

        name = cls.name

        if not (
            name.startswith("SkillBridgeTest_")
            and name == cls.settings.database
            == cls.settings.mongo_name
        ):
            raise RuntimeError("Unexpected test database name")

        PropertyReader.check_name(name)

        try:

            with MongoConnection.open(cls.settings) as db:

                db.client.drop_database(name)

        finally:

            with (
                closing(
                    pyodbc.connect(
                        cls.settings.connection_string(master=True),
                        autocommit=True,
                        timeout=8
                    )
                ) as conn,
                closing(conn.cursor()) as cur
            ):

                cur.execute(
                    f"ALTER DATABASE [{name}] SET SINGLE_USER "
                    "WITH ROLLBACK IMMEDIATE"
                )

                cur.execute(f"DROP DATABASE [{name}]")

    def setUp(self):

        with DBConnection.transaction(self.settings) as cur:

            for table in (
                "ActivityOutbox",
                "enrolments",
                "employee_skills",
                "course_skills",
                "role_skills",
                "employees",
                "courses",
                "skills",
                "roles"
            ):

                cur.execute(f"DELETE FROM dbo.{table}")

            for table in (
                "enrolments", "employees",
                "courses", "skills", "roles"
            ):

                cur.execute(
                    f"DBCC CHECKIDENT ('dbo.{table}', "
                    "RESEED, 0) WITH NO_INFOMSGS"
                )

            for sql in batches("02_sample_data.sql"):

                cur.execute(sql)

                while cur.nextset():
                    pass

        with MongoConnection.open(self.settings) as db:

            db.activity_log.delete_many({})

        self.s = self.service

    def status(self, employee, course):

        with DBConnection.transaction(self.settings) as cur:

            return cur.execute(
                "SELECT status FROM dbo.enrolments "
                "WHERE employee_id=? AND course_id=?",
                employee,
                course
            ).fetchone()[0]

    def score(self, employee=1, role=1):

        return sum(
            r["gap"] for r in self.s.gap(employee, role)
        )

    def test_01_available_seat(self):

        self.assertEqual("Enrolled", self.s.enrol(1, 3))
        self.assertEqual(self.status(1, 3), "Enrolled")

    def test_02_full_saves_waitlist_before_notice(self):

        with self.assertRaises(CourseFullError):
            self.s.enrol(1, 2)

        self.assertEqual(
            "Waitlisted", self.status(1, 2)
        )

        self.assertEqual(
            self.s.activity.find(1)[0]["operation"],
            "waitlist"
        )

    def test_03_duplicate_after_success(self):

        self.s.enrol(1, 3)

        with self.assertRaises(DuplicateEnrolmentError):
            self.s.enrol(1, 3)

        self.assertEqual(len(self.s.activity.find(1)), 1)

    def test_04_waitlist_cannot_duplicate_or_complete(self):

        with self.assertRaises(CourseFullError):
            self.s.enrol(1, 2)

        with self.assertRaises(DuplicateEnrolmentError):
            self.s.enrol(1, 2)

        with self.assertRaises(InvalidTransitionError):
            self.s.complete(1, 2)

    def test_05_baseline_and_direct_raise(self):

        self.s.assess(EmployeeSkill(1, 4, 2))

        with self.assertRaises(SkillIncreaseError):
            self.s.assess(EmployeeSkill(1, 4, 3))

        self.s.assess(EmployeeSkill(1, 4, 1))

        self.assertEqual(len(self.s.activity.find(1)), 2)

    def test_06_levels_at_both_bounds(self):

        for level in (1, 5):

            self.s.map_skill(RoleSkill(1, 4, level))

        for level in (0, 6):

            with self.assertRaises(InvalidLevelError):
                self.s.map_skill(CourseSkill(2, 1, level))

    def test_07_completion_reduces_gap_six_to_two(self):

        self.assertEqual(self.score(), 6)

        self.assertEqual(
            self.s.gap(1, 5)[2]["current_level"], 0
        )

        self.assertEqual(
            len(self.s.complete(1, 1)["changes"]), 2
        )

        self.assertEqual(self.status(1, 1), "Completed")
        self.assertEqual(self.score(), 2)
        self.assertEqual(self.score(6, 1), 7)

        with self.assertRaises(InvalidTransitionError):
            self.s.complete(1, 1)

    def test_08_different_target_and_no_negative_gap(self):

        self.assertEqual(self.score(3, 3), 5)
        self.assertEqual(self.score(1, 2), 4)

    def test_09_fifo_promotion(self):

        for employee in (5, 1):

            with self.assertRaises(CourseFullError):
                self.s.enrol(employee, 2)

        self.assertEqual(
            self.s.drop(2, 2)["promoted"], [5]
        )

        self.assertEqual(self.status(5, 2), "Enrolled")
        self.assertEqual(self.status(1, 2), "Waitlisted")

        self.assertEqual(
            self.s.complete(3, 2)["promoted"], [1]
        )

    def test_10_terminal_states(self):

        self.s.drop(1, 1)

        self.assertEqual(self.status(1, 1), "Dropped")

        with self.assertRaises(InvalidTransitionError):
            self.s.complete(1, 1)

        with self.assertRaises(InvalidTransitionError):
            self.s.drop(3, 1)

    def test_11_report_r1(self):

        self.assertEqual(
            [r["total_gap"] for r in self.s.report(1)],
            [7, 6, 5, 5, 4, 3]
        )

    def test_12_report_r2(self):

        self.assertEqual(
            [
                r["completion_rate"]
                for r in self.s.report(2)
            ],
            [
                Decimal(x)
                for x in (
                    "33.33", "0.00", "33.33",
                    "33.33", "33.33"
                )
            ]
        )

    def test_13_report_r3(self):

        self.assertEqual(
            {
                r["skill_name"]: r["roles_requiring"]
                for r in self.s.report(3)
            },
            {
                "Python": 4,
                "SQL": 4,
                "MongoDB": 2,
                "Git": 2,
                "AWS": 1,
                "JavaScript": 1
            }
        )

    def test_14_unknown_id(self):

        with self.assertRaises(RecordNotFoundError):
            self.s.gap(999, 1)

        self.assertEqual(self.s.activity.find(), [])

    def test_15_rollback_after_sql_writes(self):

        with (
            patch.object(
                self.s.activity,
                "queue",
                side_effect=DatabaseError("Simulated failure")
            ),
            self.assertRaises(DatabaseError)
        ):

            self.s.complete(1, 1)

        self.assertEqual(
            self.status(1, 1), "Enrolled"
        )

        self.assertEqual(self.s.activity.find(), [])
        self.assertEqual(self.score(), 6)

    def test_16_delivery_retry_and_counts(self):

        with patch.object(
            self.s.activity,
            "flush",
            side_effect=DatabaseError("Offline")
        ):

            self.s.complete(1, 1)

        self.assertIn("pending", self.s.warning)

        self.assertEqual(
            self.status(1, 1), "Completed"
        )

        self.assertEqual(self.s.activity.flush(), 1)
        self.assertEqual(self.s.activity.flush(), 0)

        self.assertEqual(
            self.s.activity.counts(),
            [{"_id": "complete", "count": 1}]
        )

    def test_17_find_log_by_id_and_date(self):

        self.s.gap(1, 2)
        self.s.gap(2, 1)

        today = datetime.now(UTC).date()

        yesterday = today - timedelta(days=1)

        self.assertEqual(
            len(self.s.activity.find(start=today, end=today)),
            2
        )

        self.assertEqual(
            self.s.activity.find(
                start=yesterday, end=yesterday
            ),
            []
        )

        (event,) = self.s.activity.find(record_id=1)

        self.assertEqual(event["actor"], "Test manager")
        self.assertEqual(event["details"]["role_id"], 2)

    def test_18_master_crud(self):

        samples = [

            (
                "role",
                Role(0, "Editor"),
                Role(0, "Writer")
            ),

            (
                "employee",
                Employee(
                    0, "Lee", "lee@example.org", "Testing", 1
                ),
                Employee(
                    0, "Leo", "leo@example.org", "Testing", 2
                )
            ),

            (
                "skill",
                Skill(0, "O'Brien"),
                Skill(0, "Editing")
            ),

            (
                "course",
                Course(0, "Intro", "", 2, 10),
                Course(0, "Advanced", "", 3, 20)
            )
        ]

        for kind, new, renamed in samples:

            before = len(self.s.list_records(kind))

            key = self.s.save(new)

            setattr(renamed, kind + "_id", key)

            self.s.save(renamed)

            self.assertEqual(
                vars(self.s.list_records(kind)[-1]),
                vars(renamed)
            )

            self.s.delete(kind, key)

            self.assertEqual(
                len(self.s.list_records(kind)), before
            )

    def test_19_protect_references_and_last_mapping(self):

        with self.assertRaises(ConflictError):
            self.s.delete("role", 1)

        with self.assertRaises(ConflictError):
            self.s.unmap_skill("mapping", 2, 2)

        self.assertEqual(
            len(self.s.list_records("mapping")), 7
        )

    def test_20_capacity_change(self):

        with self.assertRaises(ConflictError):

            self.s.save(
                Course(2, "SQL Masterclass", "", 2, 30)
            )

        with self.assertRaises(CourseFullError):
            self.s.enrol(1, 2)

        self.s.save(
            Course(2, "SQL Masterclass", "", 4, 30)
        )

        self.assertEqual(self.status(1, 2), "Enrolled")

    def test_21_new_course_mapping(self):

        key = self.s.save(
            Course(0, "New workshop", "", 1, 10)
        )

        with self.assertRaises(ConflictError):
            self.s.enrol(1, key)

        self.s.map_skill(CourseSkill(key, 2, 2))

        self.s.enrol(1, key)

        self.assertEqual(
            self.s.complete(1, key)["changes"],
            [{"skill_id": 2, "before": 2, "after": 4}]
        )

        self.s.unmap_skill("mapping", key, 2)

        self.assertEqual(
            len(self.s.list_records("mapping")), 7
        )

    def test_22_reports_include_empty_groups(self):

        self.s.save(
            Course(0, "New workshop", "", 3, 10)
        )

        self.s.save(Skill(0, "New skill"))

        self.assertEqual(
            self.s.report(2)[-1]["completion_rate"], 0
        )

        self.assertEqual(
            self.s.report(3)[-1]["roles_requiring"], 0
        )

    def test_23_role_skill_removal(self):

        self.s.unmap_skill("requirement", 1, 3)

        self.assertEqual(self.score(), 4)

        with self.assertRaises(RecordNotFoundError):

            self.s.unmap_skill("requirement", 1, 3)

    def test_24_waitlisted_drop(self):

        with self.assertRaises(CourseFullError):
            self.s.enrol(1, 2)

        self.assertEqual(
            self.s.drop(1, 2)["promoted"], []
        )

        self.assertEqual(self.status(1, 2), "Dropped")

        with self.assertRaises(DuplicateEnrolmentError):
            self.s.enrol(1, 2)


if __name__ == "__main__":
    main()
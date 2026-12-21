from datetime import UTC

from dao import rules
from dao.catalog import TABLES
from dao.learning_service_impl import LearningServiceImpl

from entity import (
    Course, CourseSkill, Employee,
    EmployeeSkill, Role, RoleSkill, Skill
)

from exception.errors import (
    CourseFullError,
    InvalidInputError,
    SkillBridgeError
)

from main.console import (
    choose, read_date, read_number, show_table
)

from util.property_reader import PropertyReader


MENU = """
======================================================================
                SKILLBRIDGE | Skill-Gap and Upskilling
======================================================================
 MASTER DATA                         LEARNING MANAGEMENT
  1 Manage Employees                  6 Manage Courses
  2 Manage Roles                      7 Map Courses to Skills
  3 Manage Skills                     8 Analyse Employee Skill Gap
  4 Role Skill Requirements           9 Enrol Employee in Course
  5 Manage Employee Skills           10 Complete Course
                                     11 Drop Course
 REPORTS                             12 View Enrolments
 13 Skill Gap per Employee
 14 Course Completion Rate          ACTIVITY LOG
 15 Most Required Skills             16 View Recent Activity
                                     17 Search by Record ID
  0 Exit                             18 Search by UTC Date Range
                                     19 Activity Operation Counts
======================================================================"""


def ask_level():
    return rules.level(read_number("Level (1-5)"))


class MainModule:

    def __init__(self, service):
        self.service = service

    # Display records
    def browse(self, kind=None):

        if not kind:

            names = list(TABLES)

            for number, name in enumerate(names, 1):
                print(f" {number}  {name.title()}")

            choice = choose(
                "Record type",
                [str(i + 1) for i in range(len(names))]
            )

            kind = names[int(choice) - 1]

        records = self.service.list_records(kind)

        view = [
            {
                field: getattr(item, field)
                for field in TABLES[kind].fields
            }
            for item in records
        ]

        show_table(view)

    # CRUD submenu
    def manage(self, kind):

        options = {
            "1": "Add",
            "2": "Edit",
            "3": "Delete",
            "4": "List"
        }

        action = choose(
            "   ".join(
                f"{k} {v}" for k, v in options.items()
            ),
            options
        )

        if action == "4":
            return self.browse(kind)

        key = (
            0 if action == "1"
            else read_number(kind.title() + " ID")
        )

        if action == "3":

            if choose(
                "Delete this record? (y/n)", ("y", "n")
            ) == "y":

                self.service.delete(kind, key)

                print("Record deleted.")

            else:
                print("Cancelled.")

            return

        name = rules.label(
            input("Name or title > "),
            150 if kind == "course" else 100
        )

        if kind == "role":

            item = Role(
                key,
                name,
                rules.description(input("Description > "))
            )

        elif kind == "skill":

            item = Skill(
                key,
                name,
                rules.description(input("Description > "))
            )

        elif kind == "employee":

            item = Employee(
                key,
                name,
                rules.email(input("Email > ")),
                rules.label(input("Department > "), 100),
                read_number("Assigned role ID")
            )

        else:

            item = Course(
                key,
                name,
                rules.description(input("Description > ")),
                read_number("Seats"),
                read_number("Duration in hours")
            )

        print(f"Saved {kind} ID {self.service.save(item)}.")

    # Manage role requirements and course skill links
    def mapping(self, kind="role"):

        action = choose(
            "1 Set level   2 Remove link   3 List links",
            ("1", "2", "3")
        )

        link_kind = (
            "requirement" if kind == "role" else "mapping"
        )

        if action == "3":
            return self.browse(link_kind)

        key = read_number(kind.title() + " ID")
        skill_id = read_number("Skill ID")

        if action == "2":

            self.service.unmap_skill(
                link_kind, key, skill_id
            )

            print("Link removed.")

        else:

            link = RoleSkill if kind == "role" else CourseSkill

            amount = (
                "Required level (1-5)"
                if kind == "role"
                else "Levels gained (1-5)"
            )

            self.service.map_skill(
                link(
                    key, skill_id,
                    rules.level(read_number(amount))
                )
            )

            print("Skill mapping saved.")

    # Employee skills
    def assess(self):

        if choose(
            "1 Record assessment   2 List employee skills",
            ("1", "2")
        ) == "2":

            return self.browse("assessment")

        print(
            "Record a baseline or correct a level downwards. "
            "Courses award increases."
        )

        item = EmployeeSkill(
            read_number("Employee ID"),
            read_number("Skill ID"),
            ask_level()
        )

        self.service.assess(item)

        print("Assessment saved.")

    # Skill-gap report
    def gap(self):

        rows = self.service.gap(
            read_number("Employee ID"),
            read_number("Target role ID")
        )

        if not rows:
            print("This role has no requirements yet.")
            return

        show_table(rows)

        print(
            "Gap score =",
            sum(row["gap"] for row in rows)
        )

        missing = [
            r["skill_name"]
            for r in rows
            if not r["current_level"]
        ]

        if missing:
            print(
                "Missing assessments (shown as 0) - "
                + ", ".join(missing)
            )

    # Enrol, complete or drop
    def course_action(self, choice):

        employee = read_number("Employee ID")
        course = read_number("Course ID")

        if choice == "9":

            print(self.service.enrol(employee, course))
            return

        action = (
            self.service.complete if choice == "10"
            else self.service.drop
        )

        info = action(employee, course)

        print(
            f"{info['status']} "
            f"enrolment {info['enrolment_id']}."
        )

        for change in info["changes"]:

            print(
                f"Skill {change['skill_id']}   "
                f"{change['before'] or 'Unassessed'} "
                f"-> {change['after']}"
            )

        for promoted in info["promoted"]:

            print(
                f"Employee {promoted} "
                "promoted from the waitlist."
            )

    # MongoDB activity
    def activity(self, action):

        log = self.service.activity
        count = log.flush()

        if count:
            print(f"Delivered {count} pending event(s).")

        if action == "19":

            show_table([
                {
                    "operation": r["_id"],
                    "count": r["count"]
                }
                for r in log.counts()
            ])

            return

        if action == "16":

            events = log.find()

        elif action == "17":

            events = log.find(
                record_id=read_number("Record ID")
            )

        else:

            events = log.find(
                start=read_date("From"),
                end=read_date("Through")
            )

        if not events:
            print("No matching activity.")

        for event in events:

            stamp = event["timestamp"].astimezone(
                UTC
            ).strftime("%Y-%m-%d %H:%M:%S")

            print(
                f"{stamp} UTC   "
                f"{event['actor']}   "
                f"{event['operation']}   "
                f"ID {event['record_id']}"
            )

            print("  ", event["details"])

    # Menu routing
    def execute(self, choice):

        master = {
            "1": "employee",
            "2": "role",
            "3": "skill",
            "6": "course"
        }

        if choice in master:

            self.manage(master[choice])

        elif choice == "4":

            self.mapping("role")

        elif choice == "5":

            self.assess()

        elif choice == "7":

            self.mapping("course")

        elif choice == "8":

            self.gap()

        elif choice in ("9", "10", "11"):

            self.course_action(choice)

        elif choice == "12":

            self.browse("enrolment")

        elif choice in ("13", "14", "15"):

            show_table(
                self.service.report(int(choice) - 12)
            )

        elif choice in ("16", "17", "18", "19"):

            self.activity(choice)

        else:

            raise InvalidInputError(
                "Choose a menu number from 0 to 19."
            )

    # Menu loop
    def run(self):

        while True:

            print(MENU)

            choice = input("Choice > ").strip()

            if choice == "0":
                print("Goodbye.")
                break

            self.service.warning = ""

            try:

                self.execute(choice)

            except CourseFullError as notice:

                print(notice)

            except SkillBridgeError as exc:

                print(exc)

            if self.service.warning:
                print(self.service.warning)

            input("\nPress Enter to return to the menu ")

    @staticmethod
    def main():

        try:

            settings = PropertyReader()

            while True:

                try:

                    actor = rules.label(
                        input("Your name for the activity log > ")
                    )

                    break

                except InvalidInputError as exc:
                    print(exc)

            service = LearningServiceImpl(settings, actor)

            MainModule(service).run()

        except SkillBridgeError as exc:

            print(exc)
            return 1

        except (EOFError, KeyboardInterrupt):

            print("\nSession ended.")

        return 0


if __name__ == "__main__":
    raise SystemExit(MainModule.main())
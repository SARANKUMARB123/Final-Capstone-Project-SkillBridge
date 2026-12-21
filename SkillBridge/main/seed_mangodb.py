from dao.learning_service_impl import LearningServiceImpl
from util.property_reader import PropertyReader
from util.db_connection import MongoConnection


def main():
    settings = PropertyReader()

    service = LearningServiceImpl(
        settings,
        "Demo User"
    )

    # Generate 8 master-data activity logs
    tables = [
        "employee",
        "role",
        "skill",
        "course",
        "requirement",
        "assessment",
        "mapping",
        "enrolment"
    ]

    for table in tables:
        service.list_records(table)
        print(f"Activity generated: list_{table}")

    # Generate 6 skill-gap activity logs
    employees = [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
        (6, 1)
    ]

    for employee_id, role_id in employees:
        service.gap(employee_id, role_id)
        print(
            f"Activity generated: skill_gap "
            f"for Employee {employee_id}"
        )

    # Generate 6 reporting activity logs
    for _ in range(2):
        for report_id in range(1, 4):
            service.report(report_id)
            print(f"Activity generated: report_R{report_id}")

    # Deliver any pending activity records
    service.activity.flush()

    # Verify MongoDB documents
    with MongoConnection.open(settings) as db:
        count = db.activity_log.count_documents({})

        print("\n" + "=" * 50)
        print("MONGODB SAMPLE DATA GENERATION COMPLETED")
        print("=" * 50)
        print("Database   :", db.name)
        print("Collection : activity_log")
        print("Total Documents:", count)


if __name__ == "__main__":
    main()
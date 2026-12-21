from datetime import datetime

from entity import (
    Course, CourseSkill, Employee,
    EmployeeSkill, Enrolment, Role, RoleSkill, Skill
)


def main():

    types = [
        Employee, Role, Skill, RoleSkill,
        EmployeeSkill, Course, CourseSkill, Enrolment
    ]

    print("=" * 65)
    print("SKILLBRIDGE ENTITY DEMONSTRATION")
    print("=" * 65)

    print("\nDEFAULT CONSTRUCTORS")

    for cls in types:
        print(cls())

    print("\nPARAMETERISED CONSTRUCTORS")

    rows = [
        Employee(
            1, "Arun Kumar",
            "arun@example.com", "Development", 1
        ),

        Role(
            1, "Python Developer",
            "Python application development"
        ),

        Skill(1, "Python", "Programming"),

        RoleSkill(1, 1, 5),

        EmployeeSkill(1, 1, 3),

        Course(1, "Advanced Python", "Programming", 5, 40),

        CourseSkill(1, 1, 2),

        Enrolment(
            1, 1, 1, datetime.now(), None, "Enrolled"
        )
    ]

    for row in rows:
        print(row)

    rows[0].department = "Engineering"

    print("\nUpdated department:", rows[0].department)

    print(
        "Gap:",
        max(
            0,
            rows[3].required_level -
            rows[4].current_level
        )
    )


if __name__ == "__main__":
    main()
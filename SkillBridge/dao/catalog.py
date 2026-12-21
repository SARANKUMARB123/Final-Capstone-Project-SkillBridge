from dataclasses import dataclass

from dao import rules
from entity import (
    Course, CourseSkill, Employee, EmployeeSkill,
    Enrolment, Role, RoleSkill, Skill
)

from exception.errors import InvalidInputError


@dataclass(frozen=True)
class Table:

    model: type
    name: str
    fields: tuple[str, ...]

    @property
    def key(self):
        return self.fields[0]


MASTERS = {
    "role": Table(
        Role, "roles",
        ("role_id", "role_name", "description")
    ),

    "skill": Table(
        Skill, "skills",
        ("skill_id", "skill_name", "description")
    ),

    "employee": Table(
        Employee, "employees",
        (
            "employee_id", "employee_name",
            "email", "department", "role_id"
        )
    ),

    "course": Table(
        Course, "courses",
        (
            "course_id", "course_name",
            "description", "capacity", "duration_hours"
        )
    )
}


TABLES = {
    **MASTERS,

    "requirement": Table(
        RoleSkill, "role_skills",
        ("role_id", "skill_id", "required_level")
    ),

    "mapping": Table(
        CourseSkill, "course_skills",
        ("course_id", "skill_id", "improvement_level")
    ),

    "assessment": Table(
        EmployeeSkill, "employee_skills",
        ("employee_id", "skill_id", "current_level")
    ),

    "enrolment": Table(
        Enrolment, "enrolments",
        (
            "enrolment_id", "employee_id", "course_id",
            "enrolment_date", "completion_date", "status"
        )
    )
}


def table_for(kind, choices=TABLES):

    if kind not in choices:
        raise InvalidInputError("Choose a known record type.")

    return choices[kind]


def master_data(item):

    if isinstance(item, Role):
        return (
            "role",
            item.role_id,
            [
                rules.label(item.role_name, 100),
                rules.description(item.description)
            ]
        )

    if isinstance(item, Skill):
        return (
            "skill",
            item.skill_id,
            [
                rules.label(item.skill_name, 100),
                rules.description(item.description)
            ]
        )

    if isinstance(item, Employee):
        return (
            "employee",
            item.employee_id,
            [
                rules.label(item.employee_name, 100),
                rules.email(item.email),
                rules.label(item.department, 100),
                rules.positive(item.role_id)
            ]
        )

    if isinstance(item, Course):
        return (
            "course",
            item.course_id,
            [
                rules.label(item.course_name, 150),
                rules.description(item.description),
                rules.positive(item.capacity),
                rules.positive(item.duration_hours)
            ]
        )

    raise InvalidInputError(
        "Expected a role, skill, employee or course."
    )
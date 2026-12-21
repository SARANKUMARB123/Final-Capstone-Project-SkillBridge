import re
from datetime import date

from exception.errors import (
    ConflictError,
    CourseFullError,
    DuplicateEnrolmentError,
    InvalidInputError,
    InvalidLevelError,
    InvalidTransitionError,
    SkillIncreaseError
)


def positive(value):

    if type(value) is not int or not 1 <= value <= 2147483647:
        raise InvalidInputError(
            "Enter a positive whole number up to 2147483647."
        )

    return value


def label(value, limit=80):

    if (
        not isinstance(value, str)
        or not value.strip()
        or not value.strip().isprintable()
    ):
        raise InvalidInputError("Enter a non-empty name or value.")

    value = value.strip()

    if len(value.encode("utf-16-le")) > limit * 2:
        raise InvalidInputError(f"Use at most {limit} characters.")

    return value


def email(value):

    value = label(value, 150)

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
        raise InvalidInputError(
            "Enter an email such as learner@example.com."
        )

    return value


def level(value):

    if type(value) is not int or not 1 <= value <= 5:
        raise InvalidLevelError(
            "Skill levels must be whole numbers from 1 to 5."
        )

    return value


def validate_dates(start, end):

    if type(start) is not date or type(end) is not date or start > end:
        raise InvalidInputError(
            "Use a valid start date on or before the end date."
        )


def check_assessment(old, new):

    level(new)

    if old is not None and new > old:
        raise SkillIncreaseError(
            "Complete a related course to increase "
            "an existing skill level."
        )


def check_duplicate(exists):

    if exists:
        raise DuplicateEnrolmentError(
            "Duplicate refused. This employee already "
            "requested this course."
        )


def check_seat(used, capacity):

    if used >= capacity:
        raise CourseFullError(
            "Course full. Waitlisted successfully."
        )


def check_capacity(used, new_capacity):

    if positive(new_capacity) < used:
        raise ConflictError(
            "Capacity cannot be lower than the number "
            "of enrolled employees."
        )


def check_transition(old, new):

    allowed = {
        "Waitlisted": ("Enrolled", "Dropped"),
        "Enrolled": ("Completed", "Dropped")
    }

    if new not in allowed.get(old, ()):
        raise InvalidTransitionError(
            f"Cannot change {old} to {new}."
        )


def earned_level(old, improvement):
    return min(5, (old or 0) + level(improvement))


def description(value):

    if (
        value is None
        or value == ""
        or (isinstance(value, str) and not value.strip())
    ):
        return ""

    return label(value, 255)
from datetime import date
from unittest import TestCase, main
from unittest.mock import patch

from dao import rules

from exception.errors import (
    CourseFullError,
    DuplicateEnrolmentError,
    InvalidInputError,
    InvalidLevelError,
    InvalidTransitionError,
    SkillIncreaseError
)

from main.console import read_date, read_number


class TestRules(TestCase):

    def test_level_bounds(self):

        self.assertEqual(rules.level(1), 1)
        self.assertEqual(rules.level(5), 5)

    def test_invalid_levels(self):

        for value in (0, 6, True, 2.5, "3"):

            with self.subTest(value=value), \
                    self.assertRaises(InvalidLevelError):

                rules.level(value)

    def test_positive_integer(self):

        self.assertEqual(rules.positive(3), 3)

        for value in (-1, 0, True, "1"):

            with self.assertRaises(InvalidInputError):
                rules.positive(value)

    def test_empty_input(self):

        with self.assertRaises(InvalidInputError):
            rules.label("   ")

    def test_invalid_email(self):

        with self.assertRaises(InvalidInputError):
            rules.email("bad")

    def test_date_order(self):

        with self.assertRaises(InvalidInputError):

            rules.validate_dates(
                date(2026, 12, 20),
                date(2026, 12, 1)
            )

    def test_invalid_keyboard_date(self):

        with patch(
            "builtins.input", return_value="2026-02-30"
        ), self.assertRaises(InvalidInputError):

            read_date("From")

    def test_invalid_keyboard_number(self):

        with patch(
            "builtins.input", return_value="abc"
        ), self.assertRaises(InvalidInputError):

            read_number("ID")

    def test_course_improvement(self):

        self.assertEqual(rules.earned_level(3, 2), 5)
        self.assertEqual(rules.earned_level(4, 3), 5)
        self.assertEqual(rules.earned_level(None, 2), 2)

    def test_assessment_cannot_raise(self):

        rules.check_assessment(None, 3)
        rules.check_assessment(3, 2)

        with self.assertRaises(SkillIncreaseError):
            rules.check_assessment(2, 3)

    def test_capacity_notice(self):

        rules.check_seat(2, 3)

        with self.assertRaises(CourseFullError):
            rules.check_seat(3, 3)

    def test_duplicate_refused(self):

        rules.check_duplicate(False)

        with self.assertRaises(DuplicateEnrolmentError):
            rules.check_duplicate(True)

    def test_transitions(self):

        rules.check_transition("Waitlisted", "Enrolled")
        rules.check_transition("Enrolled", "Completed")

        with self.assertRaises(InvalidTransitionError):
            rules.check_transition("Completed", "Enrolled")


if __name__ == "__main__":
    main()
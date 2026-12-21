import unittest
from datetime import datetime

from entity import (
    Course, CourseSkill, Employee,
    EmployeeSkill, Enrolment, Role, RoleSkill, Skill
)


class TestEntities(unittest.TestCase):

    def test_default_employee(self):

        self.assertEqual(Employee().employee_id, 0)
        self.assertEqual(Employee().employee_name, "")

    def test_parameterised_employee(self):

        e = Employee(
            1, "Arun Kumar", "arun@example.com",
            "Development", 1
        )

        self.assertEqual(e.employee_name, "Arun Kumar")
        self.assertEqual(e.role_id, 1)

    def test_employee_setter(self):

        e = Employee()
        e.department = "Engineering"

        self.assertEqual(e.department, "Engineering")

    def test_role(self):

        self.assertEqual(
            Role(1, "Python Developer", "Development").role_name,
            "Python Developer"
        )

    def test_role_setter(self):

        r = Role()
        r.role_name = "Data Analyst"

        self.assertEqual(r.role_name, "Data Analyst")

    def test_skill(self):

        self.assertEqual(
            Skill(1, "Python", "Programming").skill_name,
            "Python"
        )

    def test_skill_setter(self):

        s = Skill()
        s.skill_name = "SQL"

        self.assertEqual(s.skill_name, "SQL")

    def test_role_skill(self):

        self.assertEqual(
            RoleSkill(1, 1, 5).required_level, 5
        )

    def test_employee_skill(self):

        self.assertEqual(
            EmployeeSkill(1, 1, 3).current_level, 3
        )

    def test_course(self):

        c = Course(
            1, "Advanced Python", "Programming", 5, 40
        )

        self.assertEqual(
            (c.capacity, c.duration_hours), (5, 40)
        )

    def test_course_setter(self):

        c = Course()
        c.capacity = 10

        self.assertEqual(c.capacity, 10)

    def test_course_skill(self):

        self.assertEqual(
            CourseSkill(1, 1, 2).improvement_level, 2
        )

    def test_default_enrolment(self):

        self.assertEqual(Enrolment().status, "Enrolled")
        self.assertIsNone(Enrolment().completion_date)

    def test_parameterised_enrolment(self):

        date = datetime(2026, 12, 20)

        e = Enrolment(
            1, 1, 1, date, None, "Enrolled"
        )

        self.assertEqual(e.enrolment_date, date)
        self.assertEqual(e.employee_id, 1)

    def test_enrolment_status_setter(self):

        e = Enrolment()
        e.status = "Waitlisted"

        self.assertEqual(e.status, "Waitlisted")

    def test_string_representation(self):

        self.assertIn(
            "Arun Kumar",
            str(Employee(1, "Arun Kumar"))
        )


if __name__ == "__main__":
    unittest.main()
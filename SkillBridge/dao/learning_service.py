from abc import ABC, abstractmethod

from entity import (
    Course, CourseSkill, Employee,
    EmployeeSkill, Role, RoleSkill, Skill
)


class LearningService(ABC):

    @abstractmethod
    def save(self, item: Role | Skill | Course | Employee) -> int:
        pass

    @abstractmethod
    def delete(self, kind: str, record_id: int):
        pass

    @abstractmethod
    def list_records(self, kind: str) -> list:
        pass

    @abstractmethod
    def map_skill(self, link: RoleSkill | CourseSkill):
        pass

    @abstractmethod
    def unmap_skill(self, kind: str, record_id: int, skill_id: int):
        pass

    @abstractmethod
    def assess(self, assessment: EmployeeSkill):
        pass

    @abstractmethod
    def gap(self, employee_id: int, role_id: int) -> list:
        pass

    @abstractmethod
    def enrol(self, employee_id: int, course_id: int):
        pass

    @abstractmethod
    def complete(self, employee_id: int, course_id: int):
        pass

    @abstractmethod
    def drop(self, employee_id: int, course_id: int):
        pass

    @abstractmethod
    def report(self, number: int) -> list:
        pass
class EmployeeSkill:

    def __init__(self, employee_id=0, skill_id=0, current_level=1):
        self._employee_id = employee_id
        self._skill_id = skill_id
        self._current_level = current_level

    @property
    def employee_id(self):
        return self._employee_id

    @employee_id.setter
    def employee_id(self, value):
        self._employee_id = value

    @property
    def skill_id(self):
        return self._skill_id

    @skill_id.setter
    def skill_id(self, value):
        self._skill_id = value

    @property
    def current_level(self):
        return self._current_level

    @current_level.setter
    def current_level(self, value):
        self._current_level = value

    def __str__(self):
        return (
            f"Employee ID: {self.employee_id}, "
            f"Skill ID: {self.skill_id}, "
            f"Current Level: {self.current_level}"
        )
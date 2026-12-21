class RoleSkill:

    def __init__(self, role_id=0, skill_id=0, required_level=1):
        self._role_id = role_id
        self._skill_id = skill_id
        self._required_level = required_level

    @property
    def role_id(self):
        return self._role_id

    @role_id.setter
    def role_id(self, value):
        self._role_id = value

    @property
    def skill_id(self):
        return self._skill_id

    @skill_id.setter
    def skill_id(self, value):
        self._skill_id = value

    @property
    def required_level(self):
        return self._required_level

    @required_level.setter
    def required_level(self, value):
        self._required_level = value

    def __str__(self):
        return (
            f"Role ID: {self.role_id}, "
            f"Skill ID: {self.skill_id}, "
            f"Required Level: {self.required_level}"
        )
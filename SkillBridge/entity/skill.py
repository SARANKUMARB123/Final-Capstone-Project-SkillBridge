class Skill:

    def __init__(self, skill_id=0, skill_name="", description=""):
        self._skill_id = skill_id
        self._skill_name = skill_name
        self._description = description

    @property
    def skill_id(self):
        return self._skill_id

    @skill_id.setter
    def skill_id(self, value):
        self._skill_id = value

    @property
    def skill_name(self):
        return self._skill_name

    @skill_name.setter
    def skill_name(self, value):
        self._skill_name = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    def __str__(self):
        return (
            f"Skill ID: {self.skill_id}, "
            f"Skill Name: {self.skill_name}, "
            f"Description: {self.description}"
        )
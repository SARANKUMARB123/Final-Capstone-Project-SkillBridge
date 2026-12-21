class Role:

    def __init__(self, role_id=0, role_name="", description=""):
        self._role_id = role_id
        self._role_name = role_name
        self._description = description

    @property
    def role_id(self):
        return self._role_id

    @role_id.setter
    def role_id(self, value):
        self._role_id = value

    @property
    def role_name(self):
        return self._role_name

    @role_name.setter
    def role_name(self, value):
        self._role_name = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    def __str__(self):
        return (
            f"Role ID: {self.role_id}, "
            f"Role Name: {self.role_name}, "
            f"Description: {self.description}"
        )
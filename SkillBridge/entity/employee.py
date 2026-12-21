class Employee:

    def __init__(self, employee_id=0, employee_name="",
                 email="", department="", role_id=0):
        self._employee_id = employee_id
        self._employee_name = employee_name
        self._email = email
        self._department = department
        self._role_id = role_id

    @property
    def employee_id(self):
        return self._employee_id

    @employee_id.setter
    def employee_id(self, value):
        self._employee_id = value

    @property
    def employee_name(self):
        return self._employee_name

    @employee_name.setter
    def employee_name(self, value):
        self._employee_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        self._department = value

    @property
    def role_id(self):
        return self._role_id

    @role_id.setter
    def role_id(self, value):
        self._role_id = value

    def __str__(self):
        return (
            f"Employee ID: {self.employee_id}, "
            f"Employee Name: {self.employee_name}, "
            f"Email: {self.email}, "
            f"Department: {self.department}, "
            f"Role ID: {self.role_id}"
        )
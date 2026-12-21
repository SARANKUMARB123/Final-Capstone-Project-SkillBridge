class Enrolment:

    def __init__(self, enrolment_id=0, employee_id=0,
                 course_id=0, enrolment_date=None,
                 completion_date=None, status="Enrolled"):
        self._enrolment_id = enrolment_id
        self._employee_id = employee_id
        self._course_id = course_id
        self._enrolment_date = enrolment_date
        self._completion_date = completion_date
        self._status = status

    @property
    def enrolment_id(self):
        return self._enrolment_id

    @enrolment_id.setter
    def enrolment_id(self, value):
        self._enrolment_id = value

    @property
    def employee_id(self):
        return self._employee_id

    @employee_id.setter
    def employee_id(self, value):
        self._employee_id = value

    @property
    def course_id(self):
        return self._course_id

    @course_id.setter
    def course_id(self, value):
        self._course_id = value

    @property
    def enrolment_date(self):
        return self._enrolment_date

    @enrolment_date.setter
    def enrolment_date(self, value):
        self._enrolment_date = value

    @property
    def completion_date(self):
        return self._completion_date

    @completion_date.setter
    def completion_date(self, value):
        self._completion_date = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def __str__(self):
        return (
            f"Enrolment ID: {self.enrolment_id}, "
            f"Employee ID: {self.employee_id}, "
            f"Course ID: {self.course_id}, "
            f"Enrolment Date: {self.enrolment_date}, "
            f"Completion Date: {self.completion_date}, "
            f"Status: {self.status}"
        )
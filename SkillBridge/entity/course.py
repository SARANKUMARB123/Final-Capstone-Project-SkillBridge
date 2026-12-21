class Course:

    def __init__(self, course_id=0, course_name="",
                 description="", capacity=1, duration_hours=1):
        self._course_id = course_id
        self._course_name = course_name
        self._description = description
        self._capacity = capacity
        self._duration_hours = duration_hours

    @property
    def course_id(self):
        return self._course_id

    @course_id.setter
    def course_id(self, value):
        self._course_id = value

    @property
    def course_name(self):
        return self._course_name

    @course_name.setter
    def course_name(self, value):
        self._course_name = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        self._capacity = value

    @property
    def duration_hours(self):
        return self._duration_hours

    @duration_hours.setter
    def duration_hours(self, value):
        self._duration_hours = value

    def __str__(self):
        return (
            f"Course ID: {self.course_id}, "
            f"Course Name: {self.course_name}, "
            f"Description: {self.description}, "
            f"Capacity: {self.capacity}, "
            f"Duration Hours: {self.duration_hours}"
        )
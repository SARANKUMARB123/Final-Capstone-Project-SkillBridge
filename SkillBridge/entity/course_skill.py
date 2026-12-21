class CourseSkill:

    def __init__(self, course_id=0, skill_id=0, improvement_level=1):
        self._course_id = course_id
        self._skill_id = skill_id
        self._improvement_level = improvement_level

    @property
    def course_id(self):
        return self._course_id

    @course_id.setter
    def course_id(self, value):
        self._course_id = value

    @property
    def skill_id(self):
        return self._skill_id

    @skill_id.setter
    def skill_id(self, value):
        self._skill_id = value

    @property
    def improvement_level(self):
        return self._improvement_level

    @improvement_level.setter
    def improvement_level(self, value):
        self._improvement_level = value

    def __str__(self):
        return (
            f"Course ID: {self.course_id}, "
            f"Skill ID: {self.skill_id}, "
            f"Improvement Level: {self.improvement_level}"
        )
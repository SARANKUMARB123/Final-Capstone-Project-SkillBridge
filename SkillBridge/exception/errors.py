class SkillBridgeError(Exception):
    pass


class InvalidInputError(SkillBridgeError):
    pass


class RecordNotFoundError(SkillBridgeError):
    pass


class CourseFullError(SkillBridgeError):
    """BR1: Course is full and employee is waitlisted."""


class DuplicateEnrolmentError(SkillBridgeError):
    """BR2: Employee cannot request the same course twice."""


class SkillIncreaseError(SkillBridgeError):
    """BR3: Existing skill levels increase through completion."""


class InvalidLevelError(InvalidInputError):
    """BR4: Skill levels must be between 1 and 5."""


class InvalidTransitionError(SkillBridgeError):
    pass


class ConflictError(SkillBridgeError):
    pass


class DatabaseError(SkillBridgeError):
    pass
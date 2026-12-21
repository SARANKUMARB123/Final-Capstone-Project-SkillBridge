USE SkillBridgeDB;
GO

-- 1. Roles table
CREATE TABLE roles (
    role_id INT IDENTITY(1,1) PRIMARY KEY,
    role_name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255)
);
GO

-- 2. Employees table
CREATE TABLE employees (
    employee_id INT IDENTITY(1,1) PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    role_id INT NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(role_id)
);
GO

-- 3. Skills table
CREATE TABLE skills (
    skill_id INT IDENTITY(1,1) PRIMARY KEY,
    skill_name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255)
);
GO

-- 4. Role skill requirements
CREATE TABLE role_skills (
    role_id INT NOT NULL,
    skill_id INT NOT NULL,
    required_level INT NOT NULL,

    PRIMARY KEY (role_id, skill_id),

    FOREIGN KEY (role_id) REFERENCES roles(role_id),
    FOREIGN KEY (skill_id) REFERENCES skills(skill_id),

    CHECK (required_level BETWEEN 1 AND 5)
);
GO

-- 5. Employee skills
CREATE TABLE employee_skills (
    employee_id INT NOT NULL,
    skill_id INT NOT NULL,
    current_level INT NOT NULL,

    PRIMARY KEY (employee_id, skill_id),

    FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),

    FOREIGN KEY (skill_id)
        REFERENCES skills(skill_id),

    CHECK (current_level BETWEEN 1 AND 5)
);
GO

-- 6. Courses table
CREATE TABLE courses (
    course_id INT IDENTITY(1,1) PRIMARY KEY,
    course_name VARCHAR(150) NOT NULL UNIQUE,
    description VARCHAR(255),
    capacity INT NOT NULL,
    duration_hours INT NOT NULL,

    CHECK (capacity > 0),
    CHECK (duration_hours > 0)
);
GO

-- 7. Course skills junction table
CREATE TABLE course_skills (
    course_id INT NOT NULL,
    skill_id INT NOT NULL,
    improvement_level INT NOT NULL DEFAULT 1,

    PRIMARY KEY (course_id, skill_id),

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id),

    FOREIGN KEY (skill_id)
        REFERENCES skills(skill_id),

    CHECK (improvement_level BETWEEN 1 AND 5)
);
GO

-- 8. Enrolments table
CREATE TABLE enrolments (
    enrolment_id INT IDENTITY(1,1) PRIMARY KEY,
    employee_id INT NOT NULL,
    course_id INT NOT NULL,

    enrolment_date DATETIME2 NOT NULL
        DEFAULT SYSDATETIME(),

    completion_date DATETIME2 NULL,

    status VARCHAR(20) NOT NULL DEFAULT 'Enrolled',

    FOREIGN KEY (employee_id)
        REFERENCES employees(employee_id),

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id),

    UNIQUE (employee_id, course_id),

    CHECK (status IN (
        'Waitlisted',
        'Enrolled',
        'Completed',
        'Dropped'
    ))
);
GO
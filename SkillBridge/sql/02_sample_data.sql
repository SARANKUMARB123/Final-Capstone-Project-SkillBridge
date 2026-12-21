USE SkillBridgeDB;
GO

SET XACT_ABORT ON;

BEGIN TRANSACTION;

-- 1. Insert roles
INSERT INTO roles (role_name, description)
VALUES
('Python Developer', 'Python application development'),
('Data Analyst', 'Data analysis and reporting'),
('Cloud Engineer', 'Cloud infrastructure management'),
('Database Developer', 'Database design and development'),
('Full Stack Developer', 'End-to-end application development');

-- 2. Insert employees
INSERT INTO employees
(employee_name, email, department, role_id)
VALUES
('Arun Kumar', 'arun@example.com', 'Development', 1),
('Priya Sharma', 'priya@example.com', 'Analytics', 2),
('Rahul Kumar', 'rahul@example.com', 'Cloud', 3),
('Sneha Reddy', 'sneha@example.com', 'Database', 4),
('Vijay Kumar', 'vijay@example.com', 'Development', 5),
('Divya Sharma', 'divya@example.com', 'Development', 1);

-- 3. Insert skills
INSERT INTO skills (skill_name, description)
VALUES
('Python', 'Python programming'),
('SQL', 'Database querying'),
('MongoDB', 'NoSQL database management'),
('AWS', 'Cloud computing'),
('Git', 'Version control'),
('JavaScript', 'Web application development');

-- 4. Insert role skill requirements
INSERT INTO role_skills
(role_id, skill_id, required_level)
VALUES
(1, 1, 5),
(1, 2, 4),
(1, 3, 3),
(2, 1, 4),
(2, 2, 5),
(3, 1, 3),
(3, 4, 5),
(3, 5, 4),
(4, 2, 5),
(4, 3, 4),
(5, 1, 4),
(5, 2, 3),
(5, 5, 4),
(5, 6, 5);

-- 5. Insert employee skills
INSERT INTO employee_skills
(employee_id, skill_id, current_level)
VALUES
(1, 1, 3),
(1, 2, 2),
(1, 3, 1),
(2, 1, 3),
(2, 2, 3),
(3, 1, 2),
(3, 4, 3),
(3, 5, 2),
(4, 2, 3),
(4, 3, 2),
(5, 1, 3),
(5, 2, 2),
(5, 5, 3),
(5, 6, 3),
(6, 1, 2),
(6, 2, 2),
(6, 3, 1);

-- 6. Insert courses
INSERT INTO courses
(course_name, description, capacity, duration_hours)
VALUES
('Advanced Python', 'Advanced Python programming', 5, 40),
('SQL Masterclass', 'Advanced SQL concepts', 3, 30),
('MongoDB Essentials', 'MongoDB fundamentals', 5, 25),
('AWS Cloud Fundamentals', 'Cloud computing basics', 4, 35),
('Git and Web Development', 'Git and JavaScript training', 5, 30);

-- 7. Map courses to skills
INSERT INTO course_skills
(course_id, skill_id, improvement_level)
VALUES
(1, 1, 2),
(1, 2, 2),
(2, 2, 2),
(3, 3, 2),
(4, 4, 2),
(5, 5, 1),
(5, 6, 2);

-- 8. Insert enrolment records
INSERT INTO enrolments
(employee_id, course_id, status)
VALUES
(1, 1, 'Enrolled'),
(2, 1, 'Enrolled'),
(3, 1, 'Completed'),

(2, 2, 'Enrolled'),
(3, 2, 'Enrolled'),
(4, 2, 'Enrolled'),

(2, 3, 'Completed'),
(4, 3, 'Enrolled'),
(5, 3, 'Dropped'),

(1, 4, 'Enrolled'),
(3, 4, 'Completed'),
(5, 4, 'Enrolled'),

(3, 5, 'Completed'),
(5, 5, 'Enrolled'),
(6, 5, 'Waitlisted');

-- Update completion dates
UPDATE enrolments
SET completion_date = SYSDATETIME()
WHERE status = 'Completed';

COMMIT TRANSACTION;
GO

PRINT 'Sample data inserted successfully';
GO
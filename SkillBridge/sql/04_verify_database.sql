USE SkillBridgeDB;
GO

SET NOCOUNT ON;

DECLARE @Results TABLE (
    test_id INT IDENTITY(1,1),
    test_name VARCHAR(150),
    expected VARCHAR(100),
    actual VARCHAR(100),
    result VARCHAR(10)
);

DECLARE @Actual INT;

-- TC01: Verify database tables
SELECT @Actual = COUNT(*)
FROM sys.tables
WHERE name IN (
    'roles', 'employees', 'skills',
    'role_skills', 'employee_skills',
    'courses', 'course_skills', 'enrolments'
);

INSERT INTO @Results
VALUES ('Database table count', '8', @Actual,
    CASE WHEN @Actual = 8 THEN 'PASS' ELSE 'FAIL' END);

-- TC02: Verify roles
SELECT @Actual = COUNT(*) FROM roles;

INSERT INTO @Results
VALUES ('Role records', '5', @Actual,
    CASE WHEN @Actual = 5 THEN 'PASS' ELSE 'FAIL' END);

-- TC03: Verify employees
SELECT @Actual = COUNT(*) FROM employees;

INSERT INTO @Results
VALUES ('Employee records', '6', @Actual,
    CASE WHEN @Actual = 6 THEN 'PASS' ELSE 'FAIL' END);

-- TC04: Verify skills
SELECT @Actual = COUNT(*) FROM skills;

INSERT INTO @Results
VALUES ('Skill records', '6', @Actual,
    CASE WHEN @Actual = 6 THEN 'PASS' ELSE 'FAIL' END);

-- TC05: Verify courses
SELECT @Actual = COUNT(*) FROM courses;

INSERT INTO @Results
VALUES ('Course records', '5', @Actual,
    CASE WHEN @Actual = 5 THEN 'PASS' ELSE 'FAIL' END);

-- TC06: Verify enrolments
SELECT @Actual = COUNT(*) FROM enrolments;

INSERT INTO @Results
VALUES ('Enrolment records', '15', @Actual,
    CASE WHEN @Actual = 15 THEN 'PASS' ELSE 'FAIL' END);

-- TC07: Verify role skill mappings
SELECT @Actual = COUNT(*) FROM role_skills;

INSERT INTO @Results
VALUES ('Role skill mappings', '14', @Actual,
    CASE WHEN @Actual = 14 THEN 'PASS' ELSE 'FAIL' END);

-- TC08: Verify employee skill mappings
SELECT @Actual = COUNT(*) FROM employee_skills;

INSERT INTO @Results
VALUES ('Employee skill mappings', '17', @Actual,
    CASE WHEN @Actual = 17 THEN 'PASS' ELSE 'FAIL' END);

-- TC09: Verify course skill mappings
SELECT @Actual = COUNT(*) FROM course_skills;

INSERT INTO @Results
VALUES ('Course skill mappings', '7', @Actual,
    CASE WHEN @Actual = 7 THEN 'PASS' ELSE 'FAIL' END);

-- TC10: Verify SQL views
SELECT @Actual = COUNT(*)
FROM sys.views
WHERE name IN (
    'vw_employee_skill_gap',
    'vw_course_completion'
);

INSERT INTO @Results
VALUES ('SQL report views', '2', @Actual,
    CASE WHEN @Actual = 2 THEN 'PASS' ELSE 'FAIL' END);

-- TC11: Verify primary keys
SELECT @Actual = COUNT(*)
FROM sys.key_constraints
WHERE type = 'PK'
AND OBJECT_NAME(parent_object_id) IN (
    'roles', 'employees', 'skills',
    'role_skills', 'employee_skills',
    'courses', 'course_skills', 'enrolments'
);

INSERT INTO @Results
VALUES ('Primary key constraints', '8', @Actual,
    CASE WHEN @Actual = 8 THEN 'PASS' ELSE 'FAIL' END);

-- TC12: Verify foreign keys
SELECT @Actual = COUNT(*)
FROM sys.foreign_keys
WHERE OBJECT_NAME(parent_object_id) IN (
    'employees', 'role_skills',
    'employee_skills', 'course_skills',
    'enrolments'
)
AND is_disabled = 0;

INSERT INTO @Results
VALUES ('Enabled foreign key constraints', '9', @Actual,
    CASE WHEN @Actual = 9 THEN 'PASS' ELSE 'FAIL' END);

-- TC13: Verify employee skill levels
SELECT @Actual = COUNT(*)
FROM employee_skills
WHERE current_level NOT BETWEEN 1 AND 5;

INSERT INTO @Results
VALUES ('Invalid employee skill levels', '0', @Actual,
    CASE WHEN @Actual = 0 THEN 'PASS' ELSE 'FAIL' END);

-- TC14: Verify required skill levels
SELECT @Actual = COUNT(*)
FROM role_skills
WHERE required_level NOT BETWEEN 1 AND 5;

INSERT INTO @Results
VALUES ('Invalid required skill levels', '0', @Actual,
    CASE WHEN @Actual = 0 THEN 'PASS' ELSE 'FAIL' END);

-- TC15: Verify duplicate enrolments
SELECT @Actual = COUNT(*)
FROM (
    SELECT employee_id, course_id
    FROM enrolments
    GROUP BY employee_id, course_id
    HAVING COUNT(*) > 1
) AS duplicates;

INSERT INTO @Results
VALUES ('Duplicate enrolments', '0', @Actual,
    CASE WHEN @Actual = 0 THEN 'PASS' ELSE 'FAIL' END);

-- TC16: Verify Arun's skill gap
SELECT @Actual = SUM(skill_gap)
FROM vw_employee_skill_gap
WHERE employee_id = 1;

INSERT INTO @Results
VALUES ('R1 - Arun skill gap', '6',
    COALESCE(CAST(@Actual AS VARCHAR(20)), 'NULL'),
    CASE WHEN @Actual = 6 THEN 'PASS' ELSE 'FAIL' END);

-- TC17: Verify Divya's skill gap
SELECT @Actual = SUM(skill_gap)
FROM vw_employee_skill_gap
WHERE employee_id = 6;

INSERT INTO @Results
VALUES ('R1 - Divya skill gap', '7',
    COALESCE(CAST(@Actual AS VARCHAR(20)), 'NULL'),
    CASE WHEN @Actual = 7 THEN 'PASS' ELSE 'FAIL' END);

-- TC18: Verify Python course completion rate
DECLARE @Rate DECIMAL(5,2);

SELECT @Rate = completion_rate
FROM vw_course_completion
WHERE course_id = 1;

INSERT INTO @Results
VALUES ('R2 - Python completion rate', '33.33',
    COALESCE(CAST(@Rate AS VARCHAR(20)), 'NULL'),
    CASE WHEN @Rate = 33.33 THEN 'PASS' ELSE 'FAIL' END);

-- TC19: Verify SQL course completion rate
SELECT @Rate = completion_rate
FROM vw_course_completion
WHERE course_id = 2;

INSERT INTO @Results
VALUES ('R2 - SQL completion rate', '0.00',
    COALESCE(CAST(@Rate AS VARCHAR(20)), 'NULL'),
    CASE WHEN @Rate = 0.00 THEN 'PASS' ELSE 'FAIL' END);

-- TC20: Verify Python skill demand
SELECT @Actual = COUNT(DISTINCT role_id)
FROM role_skills
WHERE skill_id = 1;

INSERT INTO @Results
VALUES ('R3 - Roles requiring Python', '4', @Actual,
    CASE WHEN @Actual = 4 THEN 'PASS' ELSE 'FAIL' END);

-- TC21: Verify SQL skill demand
SELECT @Actual = COUNT(DISTINCT role_id)
FROM role_skills
WHERE skill_id = 2;

INSERT INTO @Results
VALUES ('R3 - Roles requiring SQL', '4', @Actual,
    CASE WHEN @Actual = 4 THEN 'PASS' ELSE 'FAIL' END);

-- TC22: Verify full course demo
SELECT @Actual = COUNT(*)
FROM enrolments
WHERE course_id = 2
AND status = 'Enrolled';

INSERT INTO @Results
VALUES ('Demo A1 - SQL course occupied seats', '3', @Actual,
    CASE WHEN @Actual = 3 THEN 'PASS' ELSE 'FAIL' END);

-- TC23: Verify completed enrolments
SELECT @Actual = COUNT(*)
FROM enrolments
WHERE status = 'Completed';

INSERT INTO @Results
VALUES ('Completed enrolments', '4', @Actual,
    CASE WHEN @Actual = 4 THEN 'PASS' ELSE 'FAIL' END);

-- TC24: Verify waitlisted enrolments
SELECT @Actual = COUNT(*)
FROM enrolments
WHERE status = 'Waitlisted';

INSERT INTO @Results
VALUES ('Waitlisted enrolments', '1', @Actual,
    CASE WHEN @Actual = 1 THEN 'PASS' ELSE 'FAIL' END);

-- TC25: Verify invalid enrolment statuses
SELECT @Actual = COUNT(*)
FROM enrolments
WHERE status NOT IN (
    'Enrolled', 'Waitlisted', 'Completed', 'Dropped'
);

INSERT INTO @Results
VALUES ('Invalid enrolment statuses', '0', @Actual,
    CASE WHEN @Actual = 0 THEN 'PASS' ELSE 'FAIL' END);

-- ==========================================
-- DISPLAY TEST CASE RESULTS
-- ==========================================

PRINT '=========================================';
PRINT '       SKILLBRIDGE DATABASE TESTING      ';
PRINT '=========================================';

SELECT
    CONCAT('TC', RIGHT('00' + CAST(test_id AS VARCHAR(10)), 2))
        AS TestCase,
    test_name AS TestDescription,
    expected AS Expected,
    actual AS Actual,
    result AS Result
FROM @Results
ORDER BY test_id;

-- ==========================================
-- TEST SUMMARY
-- ==========================================

SELECT
    COUNT(*) AS TotalTests,
    SUM(CASE WHEN result = 'PASS' THEN 1 ELSE 0 END)
        AS Passed,
    SUM(CASE WHEN result = 'FAIL' THEN 1 ELSE 0 END)
        AS Failed,
    CAST(
        100.0 * SUM(CASE WHEN result = 'PASS'
                        THEN 1 ELSE 0 END)
        / COUNT(*)
        AS DECIMAL(5,2)
    ) AS PassPercentage
FROM @Results;

-- Overall result
IF EXISTS (SELECT 1 FROM @Results WHERE result = 'FAIL')
BEGIN
    PRINT 'FINAL RESULT: DATABASE VERIFICATION FAILED';
END
ELSE
BEGIN
    PRINT 'FINAL RESULT: ALL 25 TEST CASES PASSED';
END;
GO
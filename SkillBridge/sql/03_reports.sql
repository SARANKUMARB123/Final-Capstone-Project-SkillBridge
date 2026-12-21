-- Employee Skill Gap View

CREATE OR ALTER VIEW dbo.vw_employee_skill_gap AS
SELECT
    e.employee_id,
    e.employee_name,
    r.role_id,
    r.role_name,
    s.skill_id,
    s.skill_name,
    rs.required_level,
    COALESCE(es.current_level, 0) AS current_level,
    CASE
        WHEN rs.required_level > COALESCE(es.current_level, 0)
        THEN rs.required_level - COALESCE(es.current_level, 0)
        ELSE 0
    END AS skill_gap
FROM dbo.employees e
JOIN dbo.roles r
    ON r.role_id = e.role_id
JOIN dbo.role_skills rs
    ON rs.role_id = r.role_id
JOIN dbo.skills s
    ON s.skill_id = rs.skill_id
LEFT JOIN dbo.employee_skills es
    ON es.employee_id = e.employee_id
    AND es.skill_id = s.skill_id;
GO


-- Course Completion View

CREATE OR ALTER VIEW dbo.vw_course_completion AS
SELECT
    c.course_id,
    c.course_name,
    COUNT(e.enrolment_id) AS total_enrolments,
    SUM(
        CASE
            WHEN e.status = 'Completed' THEN 1
            ELSE 0
        END
    ) AS completed_count,
    CAST(
        COALESCE(
            100.0 * SUM(
                CASE
                    WHEN e.status = 'Completed' THEN 1
                    ELSE 0
                END
            ) / NULLIF(COUNT(e.enrolment_id), 0),
            0
        ) AS DECIMAL(5, 2)
    ) AS completion_rate
FROM dbo.courses c
LEFT JOIN dbo.enrolments e
    ON e.course_id = c.course_id
GROUP BY
    c.course_id,
    c.course_name;
GO


-- R1: Skill Gap per Employee

SELECT
    e.employee_id,
    e.employee_name,
    r.role_name,
    COALESCE(SUM(g.skill_gap), 0) AS total_gap
FROM dbo.employees e
JOIN dbo.roles r
    ON r.role_id = e.role_id
LEFT JOIN dbo.vw_employee_skill_gap g
    ON g.employee_id = e.employee_id
GROUP BY
    e.employee_id,
    e.employee_name,
    r.role_name
ORDER BY
    total_gap DESC,
    e.employee_id;
GO


-- R2: Course Completion Rate

SELECT
    course_id,
    course_name,
    total_enrolments,
    completed_count,
    completion_rate
FROM dbo.vw_course_completion
ORDER BY course_id;
GO


-- R3: Most Required Skills

SELECT
    s.skill_id,
    s.skill_name,
    COUNT(DISTINCT rs.role_id) AS roles_requiring,
    CAST(
        AVG(
            CAST(rs.required_level AS DECIMAL(5, 2))
        ) AS DECIMAL(5, 2)
    ) AS average_required_level
FROM dbo.skills s
LEFT JOIN dbo.role_skills rs
    ON rs.skill_id = s.skill_id
GROUP BY
    s.skill_id,
    s.skill_name
ORDER BY
    roles_requiring DESC,
    s.skill_id;
GO
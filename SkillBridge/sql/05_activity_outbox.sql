IF OBJECT_ID('dbo.ActivityOutbox','U') IS NULL
CREATE TABLE dbo.ActivityOutbox (
    event_id CHAR(36) PRIMARY KEY,
    payload NVARCHAR(MAX) NOT NULL
        CHECK(ISJSON(payload) = 1)
);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'ix_enrolment_seats'
    AND object_id = OBJECT_ID('dbo.enrolments')
)
CREATE INDEX ix_enrolment_seats
ON dbo.enrolments(course_id, status, enrolment_id);
GO
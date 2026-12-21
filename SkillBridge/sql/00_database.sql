IF DB_ID('SkillBridgeDB') IS NULL
BEGIN
    CREATE DATABASE SkillBridgeDB;
END;
GO

USE SkillBridgeDB;
GO

SELECT DB_NAME() AS CurrentDatabase;
GO
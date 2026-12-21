<div align="center">

# 🎓 SkillBridge

### Skill-Gap and Upskilling Learning Platform

**Python Foundation Training | Hexaware Capstone Project**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-Database-CC2927?style=for-the-badge&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-NoSQL-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Git](https://img.shields.io/badge/Git-Version_Control-F05032?style=for-the-badge&logo=git&logoColor=white)

![Architecture](https://img.shields.io/badge/Architecture-Layered-0052CC?style=flat-square)
![Application](https://img.shields.io/badge/Application-Console-00897B?style=flat-square)
![Sprints](https://img.shields.io/badge/Sprints-3-blueviolet?style=flat-square)
![Testing](https://img.shields.io/badge/Testing-Unittest-success?style=flat-square)

**Developed by Saran Kumar B**

[Project Overview](#-project-overview) •
[Features](#-key-features) •
[Architecture](#-system-architecture) •
[Installation](#-installation-and-setup) •
[Testing](#-testing-and-quality-assurance) •
[Deliverables](#-project-deliverables)

</div>

---

## 📌 Project Overview

SkillBridge is a console-based employee learning and development platform designed to identify employee skill gaps, manage training courses, track employee enrolments and improve workforce competencies.

The application enables organizations to compare employee skill levels against job role requirements and monitor improvements after successful course completion.

It combines Python programming, object-oriented design, relational database management, NoSQL integration and automated testing.

| Project Information | Details |
|---|---|
| Project Name | SkillBridge |
| Business Domain | Education / HR Technology |
| Training Track | Python Foundation |
| Organization | Hexaware |
| Application Type | Console-Based Application |
| Programming Language | Python 3.13 |
| Relational Database | Microsoft SQL Server |
| NoSQL Database | MongoDB |
| Architecture | Layered Architecture |
| Development Methodology | Agile Scrum |
| Number of Sprints | 3 |
| Planned Duration | 10 Working Days |

---

## 🎯 Business Problem

Organizations often face challenges in identifying employee skill deficiencies and providing relevant training opportunities.

### Existing Challenges

- Manual employee skill assessment.
- Difficulty identifying competency gaps.
- Lack of centralized training management.
- Inefficient course allocation.
- Limited visibility into employee learning progress.
- Difficulty tracking training effectiveness.

### Proposed Solution

SkillBridge provides a centralized platform supporting:

- Employee management.
- Role-based skill requirements.
- Automated skill-gap analysis.
- Course and training management.
- Course capacity validation.
- Automatic waitlist management.
- Employee skill improvement.
- Analytical reporting.
- MongoDB activity logging.

---

## 👥 System Actors

| Actor | Responsibilities |
|---|---|
| Employee | Review skill gaps and participate in training courses. |
| Manager | Monitor employee competencies and training requirements. |
| L&D Administrator | Manage employees, roles, courses, assessments and reports. |

The current application records the operator's name for activity logging. Authentication and role-based access control are future enhancements.

---

## 🚀 Key Features

| Feature | Implementation |
|---|---|
| Employee Management | ✅ Implemented |
| Role Management | ✅ Implemented |
| Skill Management | ✅ Implemented |
| Role-Skill Mapping | ✅ Implemented |
| Employee Skill Assessment | ✅ Implemented |
| Course Management | ✅ Implemented |
| Course-Skill Mapping | ✅ Implemented |
| Skill-Gap Analysis | ✅ Implemented |
| Course Enrolment | ✅ Implemented |
| Automatic Waitlisting | ✅ Implemented |
| Duplicate Enrolment Prevention | ✅ Implemented |
| Course Completion | ✅ Implemented |
| Automatic Skill Improvement | ✅ Implemented |
| Course Withdrawal | ✅ Implemented |
| FIFO Waitlist Promotion | ✅ Implemented |
| SQL Analytical Reports | ✅ Implemented |
| MongoDB Activity Logging | ✅ Implemented |
| Custom Exception Handling | ✅ Implemented |
| Automated Testing | ✅ Implemented |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core application development |
| SQL Server | Relational database management |
| MongoDB | Activity logging |
| SSMS | SQL database administration |
| MongoDB Compass | Document visualization |
| pyodbc | SQL Server connectivity |
| pymongo | MongoDB connectivity |
| configparser | Configuration management |
| unittest | Automated testing |
| pytest | Additional test runner |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source code management |

---

## 🏗️ System Architecture

SkillBridge follows a layered architecture that separates presentation, business logic, data access and database management.

```mermaid
flowchart TD

    A["Employee / Manager / L&D Admin"]
    B["Console Interface"]
    C["MainModule"]
    D["Learning Service"]
    E["Business Rules"]
    F["Entity Classes"]
    G["Database Connection"]
    H[("SQL Server - SkillBridgeDB")]
    I["ActivityOutbox"]
    J["Activity DAO"]
    K[("MongoDB - SkillBridgeLog")]
    L["Exception Handling"]
    M["Configuration Reader"]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    G --> H
    H --> I
    I --> J
    J --> K

    C --> J
    D --> L
    L --> C
    M --> G
    M --> J

    style A fill:#17365D,color:#fff
    style B fill:#2563EB,color:#fff
    style C fill:#2563EB,color:#fff
    style D fill:#00897B,color:#fff
    style E fill:#00897B,color:#fff
    style F fill:#00897B,color:#fff
    style H fill:#B91C1C,color:#fff
    style K fill:#15803D,color:#fff
    style L fill:#D97706,color:#fff
```

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Entity Layer | Represents business entities and domain data. |
| DAO Layer | Implements business operations and database access. |
| Exception Layer | Handles application-specific errors. |
| Utility Layer | Manages configuration and database connections. |
| Main Layer | Provides the interactive console interface. |
| Testing Layer | Verifies application functionality. |
| Database Layer | Stores relational and activity data. |

---

## 🔄 Agile Scrum Methodology

SkillBridge follows the **Agile Scrum methodology**, an iterative and incremental software development approach in which the complete application is divided into smaller, manageable development cycles called sprints.

The project is structured into three consecutive sprints covering database design, object-oriented programming, business logic, database integration, application development, testing and documentation.

Each sprint builds upon the deliverables of the previous sprint.

### 📋 Agile Project Overview

| Parameter | Details |
|---|---|
| Methodology | Agile Scrum |
| Project Name | SkillBridge |
| Project Key | SB |
| Total Sprints | 3 |
| Planned Duration | 10 Working Days |
| Technical Work Items | 40 |
| Task Management Approach | Scrum Task Board |
| Version Control | Git and GitHub |
| Development Approach | Iterative and Incremental |
| Application Architecture | Layered Architecture |

---

### 🔁 Agile Development Lifecycle

```mermaid
flowchart LR

    A["Product Backlog"]
    B["Sprint Planning"]
    C["Sprint Backlog"]
    D["Development"]
    E["Testing"]
    F["Sprint Review"]
    G["Retrospective"]
    H["Final Delivery"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G -->|Next Sprint| B
    G -->|Final Sprint| H

    style A fill:#17365D,color:#fff
    style B fill:#2563EB,color:#fff
    style C fill:#2563EB,color:#fff
    style D fill:#00897B,color:#fff
    style E fill:#D97706,color:#fff
    style F fill:#7C3AED,color:#fff
    style G fill:#475569,color:#fff
    style H fill:#15803D,color:#fff
```

### 📅 Scrum Ceremonies

The case study defines the following Scrum ceremonies and development practices.

| Ceremony | Purpose | Frequency |
|---|---|---|
| Sprint Planning | Identify tasks, objectives and deliverables. | Beginning of each sprint |
| Daily Stand-up | Discuss completed tasks, upcoming work and blockers. | Daily – 15 minutes |
| Backlog Management | Organize requirements and prioritize tasks. | Throughout development |
| Sprint Review | Demonstrate completed functionality to the trainer. | End of each sprint |
| Sprint Retrospective | Identify improvements for the next sprint. | End of sprint – 10 minutes |
| Final Demonstration | Present the integrated application and evidence. | Final sprint – 10 minutes |

---

## 📅 Sprint Planning and Execution

The development activities are distributed across three sprints according to the original capstone requirements.

```mermaid
flowchart LR

    A["SPRINT 1<br/>Database and Domain Model<br/>Days 1-3<br/>10 Tasks"]

    B["SPRINT 2<br/>Data Access and Business Logic<br/>Days 4-7<br/>16 Tasks"]

    C["SPRINT 3<br/>Application, Testing and Delivery<br/>Days 8-10<br/>14 Tasks"]

    D["Integrated SkillBridge<br/>Application"]

    A --> B
    B --> C
    C --> D

    style A fill:#17365D,color:#fff
    style B fill:#2563EB,color:#fff
    style C fill:#00897B,color:#fff
    style D fill:#15803D,color:#fff
```

### 📊 Sprint Implementation Dashboard

| Sprint | Duration | Technical Tasks | Completed | Implementation |
|---|---|---:|---:|---|
| Sprint 1 | Days 1–3 | 10 | 10 | ✅ Complete |
| Sprint 2 | Days 4–7 | 16 | 16 | ✅ Complete |
| Sprint 3 | Days 8–10 | 14 | 14 | ✅ Complete |
| **Total** | **10 Days** | **40** | **40** | **100%** |

> [!NOTE]
> The completion figures represent the technical work breakdown of the reference implementation. Actual Jira transitions, trainer approvals and final submission are tracked separately.

---

## 🟦 Sprint 1 — Database and Domain Model

![Sprint](https://img.shields.io/badge/Sprint-01-17365D?style=for-the-badge)
![Duration](https://img.shields.io/badge/Duration-3_Days-blue?style=for-the-badge)
![Tasks](https://img.shields.io/badge/Tasks-10-success?style=for-the-badge)
![Implementation](https://img.shields.io/badge/Implementation-Complete-brightgreen?style=for-the-badge)

### 🎯 Sprint Objective

Design and implement the foundational database structure and Python domain model required for the SkillBridge application.

### 📝 Activities Performed

| Task ID | Task Description | Status |
|---|---|---|
| SB-01 | Initialize the project and layered package structure. | ✅ Done |
| SB-02 | Analyze functional requirements and business rules. | ✅ Done |
| SB-03 | Design the Entity Relationship Diagram. | ✅ Done |
| SB-04 | Normalize the database using Third Normal Form. | ✅ Done |
| SB-05 | Create the SkillBridgeDB database and domain tables. | ✅ Done |
| SB-06 | Implement primary keys, foreign keys and constraints. | ✅ Done |
| SB-07 | Insert sample master and transaction data. | ✅ Done |
| SB-08 | Develop SQL views and analytical reporting queries. | ✅ Done |
| SB-09 | Implement eight Python entity classes. | ✅ Done |
| SB-10 | Develop and verify database validation scripts. | ✅ Done |

### 🏗️ Sprint 1 Development Workflow

```mermaid
flowchart TD

    A["Requirement Analysis"]
    B["ER Diagram Design"]
    C["Database Normalization"]
    D["Database Creation"]
    E["Tables and Constraints"]
    F["Sample Data"]
    G["SQL Views and Reports"]
    H["Python Entity Classes"]
    I["Database Verification"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    E --> H
    G --> I
    H --> I

    style A fill:#17365D,color:#fff
    style D fill:#2563EB,color:#fff
    style H fill:#00897B,color:#fff
    style I fill:#15803D,color:#fff
```

<details>
<summary><strong>📁 View Sprint 1 Files</strong></summary>

```text
entity/
├── __init__.py
├── employee.py
├── role.py
├── skill.py
├── role_skill.py
├── employee_skill.py
├── course.py
├── course_skill.py
└── enrolment.py

sql/
├── 00_database.sql
├── 01_tables.sql
├── 02_sample_data.sql
├── 03_reports.sql
└── 04_verify_database.sql
```

</details>

### 📚 Concepts Implemented

- Database Management Systems
- Entity Relationship Modelling
- Third Normal Form (3NF)
- Primary and Foreign Keys
- Junction Tables
- Database Constraints
- SQL Joins
- Aggregate Functions
- SQL Views
- Object-Oriented Programming
- Encapsulation
- Constructors
- Properties and Accessors

### 📦 Sprint 1 Deliverables

| Deliverable | Outcome |
|---|---|
| ER Diagram | Eight domain entities and their relationships |
| SQL Database | SkillBridgeDB |
| Domain Tables | 8 |
| Foreign Keys | 9 |
| Dedicated Junction Tables | 3 |
| Database Views | 2 |
| Analytical Reports | 3 |
| Entity Classes | 8 |
| SQL Verification Checks | 25 |

### ✅ Sprint 1 Outcome

The database foundation and Python domain models were established, providing a structured and normalized data model for subsequent business logic development.

**Git Milestone:** `sprint-1`

---

## 🟩 Sprint 2 — Data Access and Business Logic

![Sprint](https://img.shields.io/badge/Sprint-02-00897B?style=for-the-badge)
![Duration](https://img.shields.io/badge/Duration-4_Days-blue?style=for-the-badge)
![Tasks](https://img.shields.io/badge/Tasks-16-success?style=for-the-badge)
![Implementation](https://img.shields.io/badge/Implementation-Complete-brightgreen?style=for-the-badge)

### 🎯 Sprint Objective

Implement the application business logic, database connectivity, service abstraction, employee skill-gap analysis, course management and MongoDB activity logging.

### 📝 Activities Performed

| Task ID | Task Description | Status |
|---|---|---|
| SB-11 | Implement configuration management using configparser. | ✅ Done |
| SB-12 | Establish SQL Server connectivity using pyodbc. | ✅ Done |
| SB-13 | Establish MongoDB connectivity using pymongo. | ✅ Done |
| SB-14 | Develop the abstract LearningService interface. | ✅ Done |
| SB-15 | Implement master-data CRUD operations. | ✅ Done |
| SB-16 | Implement role-skill requirement mapping. | ✅ Done |
| SB-17 | Develop employee competency assessments. | ✅ Done |
| SB-18 | Implement the skill-gap calculation algorithm. | ✅ Done |
| SB-19 | Implement course-skill mapping. | ✅ Done |
| SB-20 | Develop course enrolment and capacity management. | ✅ Done |
| SB-21 | Implement all four mandatory business rules. | ✅ Done |
| SB-22 | Implement enrolment lifecycle and FIFO waitlisting. | ✅ Done |
| SB-23 | Implement automatic skill improvement after completion. | ✅ Done |
| SB-24 | Implement database transactions, commit and rollback. | ✅ Done |
| SB-25 | Develop custom exception classes. | ✅ Done |
| SB-26 | Implement MongoDB activity logging and aggregation. | ✅ Done |

### 🏗️ Sprint 2 Development Workflow

```mermaid
flowchart TD

    A["Configuration Management"]
    B["Database Connectivity"]
    C["Abstract Service Interface"]
    D["Service Implementation"]
    E["Business Rule Validation"]
    F["CRUD Operations"]
    G["Skill-Gap Analysis"]
    H["Course Management"]
    I["Transaction Management"]
    J[("SQL Server")]
    K["Activity DAO"]
    L[("MongoDB")]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    E --> H
    F --> I
    G --> I
    H --> I
    I --> J
    J -->|Activity Outbox| K
    K --> L

    style A fill:#17365D,color:#fff
    style D fill:#2563EB,color:#fff
    style E fill:#D97706,color:#fff
    style J fill:#B91C1C,color:#fff
    style L fill:#15803D,color:#fff
```

<details>
<summary><strong>📁 View Sprint 2 Files</strong></summary>

```text
dao/
├── __init__.py
├── catalog.py
├── rules.py
├── learning_service.py
├── learning_service_impl.py
└── activity_dao.py

exception/
├── __init__.py
└── errors.py

util/
├── __init__.py
├── property_reader.py
├── db_connection.py
└── scripts.py

sql/
└── 05_activity_outbox.sql

config.example.ini
requirements.txt
```

</details>

### 📚 Concepts Implemented

- Abstraction
- Inheritance
- Polymorphism
- Abstract Base Classes
- Data Access Object Pattern
- CRUD Operations
- Parameterized SQL Queries
- Database Connectivity
- Exception Handling
- Transaction Management
- Context Managers
- Python Collections
- Configuration Management
- MongoDB Document Operations
- MongoDB Aggregation
- Transactional Outbox Pattern

### 📦 Sprint 2 Deliverables

| Deliverable | Implementation |
|---|---|
| Configuration Management | PropertyReader |
| SQL Connectivity | DBConnection |
| MongoDB Connectivity | MongoConnection |
| Service Interface | LearningService |
| Service Implementation | LearningServiceImpl |
| Business Validation | rules.py |
| Custom Exceptions | errors.py |
| Activity Logging | ActivityDAO |
| Functional Requirements | FR1–FR5 |
| Business Rules | BR1–BR4 |
| Analytical Reports | R1–R3 |

### ✅ Sprint 2 Outcome

The application business logic was integrated with SQL Server and MongoDB. Employee assessments, course management, automatic waitlisting, skill improvements and activity logging were implemented through the service layer.

**Git Milestone:** `sprint-2`

---

## 🟪 Sprint 3 — Application, Testing and Delivery

![Sprint](https://img.shields.io/badge/Sprint-03-7C3AED?style=for-the-badge)
![Duration](https://img.shields.io/badge/Duration-3_Days-blue?style=for-the-badge)
![Tasks](https://img.shields.io/badge/Tasks-14-success?style=for-the-badge)
![Implementation](https://img.shields.io/badge/Implementation-Complete-brightgreen?style=for-the-badge)

### 🎯 Sprint Objective

Integrate all application components into a complete menu-driven console application, perform automated testing, validate business scenarios and prepare the final technical documentation.

### 📝 Activities Performed

| Task ID | Task Description | Status |
|---|---|---|
| SB-27 | Develop the menu-driven MainModule. | ✅ Done |
| SB-28 | Integrate all application layers. | ✅ Done |
| SB-29 | Implement console input validation. | ✅ Done |
| SB-30 | Integrate exception handling with the console. | ✅ Done |
| SB-31 | Integrate analytical SQL reports. | ✅ Done |
| SB-32 | Implement MongoDB activity menu operations. | ✅ Done |
| SB-33 | Develop MongoDB demonstration data generation. | ✅ Done |
| SB-34 | Develop 16 entity unit tests. | ✅ Done |
| SB-35 | Develop 13 business-rule unit tests. | ✅ Done |
| SB-36 | Develop 24 database integration tests. | ✅ Done |
| SB-37 | Execute and verify reference test suites. | ✅ Done |
| SB-38 | Validate mandatory demonstration scenarios A1 and A2. | ✅ Done |
| SB-39 | Review code structure and technical documentation. | ✅ Done |
| SB-40 | Prepare the complete GitHub README. | ✅ Done |

### 🏗️ Sprint 3 Development Workflow

```mermaid
flowchart TD

    A["Application Integration"]
    B["Console Menu Development"]
    C["Input Validation"]
    D["Exception Handling"]
    E["Unit Testing"]
    F["Integration Testing"]
    G["SQL Verification"]
    H["Business Scenario Validation"]
    I["Bug Fixing"]
    J["Technical Documentation"]
    K["Submission Preparation"]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    E --> H
    F --> H
    G --> H
    H -->|Issues Found| I
    I --> E
    H -->|Validation Passed| J
    J --> K

    style A fill:#17365D,color:#fff
    style B fill:#2563EB,color:#fff
    style E fill:#00897B,color:#fff
    style F fill:#00897B,color:#fff
    style G fill:#00897B,color:#fff
    style I fill:#D97706,color:#fff
    style K fill:#15803D,color:#fff
```

<details>
<summary><strong>📁 View Sprint 3 Files</strong></summary>

```text
main/
├── __init__.py
├── main_module.py
├── console.py
├── setup_database.py
├── check_connections.py
├── verify_database.py
├── entity_demo.py
└── seed_mangodb.py

tests/
├── __init__.py
├── test_entities.py
├── test_rules.py
└── live_checks.py

docs/
└── screenshots/

evidence/
README.md
.gitignore
```

</details>

### 📚 Concepts Implemented

- Menu-driven Programming
- Conditional Statements
- Iterative Statements
- Input Validation
- Error Handling
- Application Integration
- Unit Testing
- Integration Testing
- Mocking
- Assertions
- Boundary Testing
- Database Verification
- Technical Documentation
- Version Control

### 📦 Sprint 3 Deliverables

| Deliverable | Outcome |
|---|---|
| Console Menu | 19 functional options |
| Entity Unit Tests | 16 |
| Business Rule Unit Tests | 13 |
| Database Integration Tests | 24 |
| SQL Verification Checks | 25 |
| Mandatory Demo Scenarios | A1 and A2 |
| Application Documentation | README.md |
| Activity Logging | MongoDB integration |

### ✅ Sprint 3 Outcome

All application modules were integrated into a single executable console application. Automated test suites, database verification scripts, business scenarios and technical documentation were prepared for final evaluation.

**Git Milestone:** `sprint-3`

---

## 📊 Agile Project Analytics

### Sprint-wise Task Distribution

```mermaid
pie showData
    title Technical Work Items by Sprint
    "Sprint 1 - Database and Domain Model" : 10
    "Sprint 2 - Data Access and Business Logic" : 16
    "Sprint 3 - Application and Testing" : 14
```

### Sprint-wise Technical Tasks

```mermaid
xychart-beta
    title "Technical Tasks by Sprint"
    x-axis ["Sprint 1", "Sprint 2", "Sprint 3"]
    y-axis "Number of Tasks" 0 --> 20
    bar [10, 16, 14]
```

### Cumulative Implementation Progress

```mermaid
xychart-beta
    title "Cumulative Technical Tasks"
    x-axis ["Start", "Sprint 1", "Sprint 2", "Sprint 3"]
    y-axis "Completed Tasks" 0 --> 40
    line [0, 10, 26, 40]
```

### Sprint Burndown Based on Task Allocation

```mermaid
xychart-beta
    title "Remaining Technical Work Items"
    x-axis ["Start", "Sprint 1", "Sprint 2", "Sprint 3"]
    y-axis "Remaining Tasks" 0 --> 40
    line [40, 30, 14, 0]
```

These charts visualize the sprint-level technical task breakdown. They are derived from the project plan and implementation summary.

---

## 📋 Scrum Task Board

| 📝 To Do | 🔄 In Progress | ✅ Done |
|---|---|---|
| — | — | Database Design |
| — | — | Entity Development |
| — | — | SQL Server Connectivity |
| — | — | MongoDB Connectivity |
| — | — | Business Logic |
| — | — | CRUD Operations |
| — | — | Skill-Gap Analysis |
| — | — | Course Management |
| — | — | Exception Handling |
| — | — | Console Application |
| — | — | Automated Test Development |
| — | — | Technical Documentation |

### Technical Task Summary

| Metric | Count |
|---|---:|
| Total Technical Tasks | 40 |
| To Do | 0 |
| In Progress | 0 |
| Completed | 40 |
| Reference Implementation Completion | 100% |

---

## 📑 Sprint Review Summary

| Sprint | Primary Objective | Technical Outcome |
|---|---|---|
| Sprint 1 | Establish database and domain foundation | Database schema, relationships, SQL scripts and entity models |
| Sprint 2 | Implement application business logic | Database connectivity, business rules, service layer and activity logging |
| Sprint 3 | Integrate and validate application | Interactive console, automated testing and technical documentation |

### Lessons Learned

| Sprint | Key Learning | Improvement Opportunity |
|---|---|---|
| Sprint 1 | Importance of normalized database design | Identify relationship constraints during initial planning. |
| Sprint 2 | Importance of reusable service methods and transactions | Reduce duplicated validation and database access logic. |
| Sprint 3 | Importance of automated testing and integration | Introduce continuous integration for future releases. |

---

## 📌 Definition of Done

A development task is considered complete when the applicable conditions are satisfied:

- [x] Functional requirements are implemented.
- [x] Business rules are enforced.
- [x] Input validation is implemented.
- [x] Custom exceptions are handled.
- [x] Database operations use parameterized queries.
- [x] Database resources are properly managed.
- [x] Transaction handling is implemented.
- [x] Automated tests are developed.
- [x] Reference test suites are verified.
- [x] Technical documentation is prepared.

### Final Submission Checklist

- [ ] Attach actual local execution screenshots.
- [ ] Confirm local unit and integration test results.
- [ ] Verify Git sprint tags.
- [ ] Complete the final trainer demonstration.
- [ ] Share the GitHub repository with the trainer and Hexavarsity.

---

## 📂 Project Structure

```text
SkillBridge/
│
├── entity/
│   ├── __init__.py
│   ├── employee.py
│   ├── role.py
│   ├── skill.py
│   ├── role_skill.py
│   ├── employee_skill.py
│   ├── course.py
│   ├── course_skill.py
│   └── enrolment.py
│
├── dao/
│   ├── __init__.py
│   ├── catalog.py
│   ├── rules.py
│   ├── learning_service.py
│   ├── learning_service_impl.py
│   └── activity_dao.py
│
├── exception/
│   ├── __init__.py
│   └── errors.py
│
├── util/
│   ├── __init__.py
│   ├── property_reader.py
│   ├── db_connection.py
│   └── scripts.py
│
├── main/
│   ├── __init__.py
│   ├── main_module.py
│   ├── console.py
│   ├── setup_database.py
│   ├── check_connections.py
│   ├── verify_database.py
│   ├── entity_demo.py
│   └── seed_mangodb.py
│
├── tests/
│   ├── __init__.py
│   ├── test_entities.py
│   ├── test_rules.py
│   └── live_checks.py
│
├── sql/
│   ├── 00_database.sql
│   ├── 01_tables.sql
│   ├── 02_sample_data.sql
│   ├── 03_reports.sql
│   ├── 04_verify_database.sql
│   └── 05_activity_outbox.sql
│
├── docs/
│   └── screenshots/
│
├── evidence/
├── config.example.ini
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 📚 Module Documentation

<details>
<summary><strong>📁 Entity Folder — Domain Models</strong></summary>

| Filename | Description |
|---|---|
| employee.py | Represents employee information. |
| role.py | Represents organizational job roles. |
| skill.py | Represents professional competencies. |
| role_skill.py | Maps roles to required skill levels. |
| employee_skill.py | Stores employee competency levels. |
| course.py | Represents training courses. |
| course_skill.py | Defines course skill improvements. |
| enrolment.py | Represents course enrolments and status. |
| \_\_init\_\_.py | Initializes the entity package. |

### Programming Concepts

- Encapsulation
- Constructors
- Properties
- Getters and setters
- Object creation
- String representation
- Class associations

</details>

<details>
<summary><strong>📁 DAO Folder — Business Logic and Data Access</strong></summary>

| Filename | Description |
|---|---|
| catalog.py | Defines database table and column mappings. |
| rules.py | Implements reusable business validation. |
| learning_service.py | Defines the abstract service contract. |
| learning_service_impl.py | Implements application business operations. |
| activity_dao.py | Manages MongoDB activity logging. |

### Programming Concepts

- Abstraction
- Inheritance
- Polymorphism
- Parameterized SQL queries
- CRUD operations
- Transactions
- Collections
- Business validation

</details>

<details>
<summary><strong>📁 Exception Folder — Error Handling</strong></summary>

The exception layer contains custom exceptions for business rules, invalid input and database failures.

| Exception | Purpose |
|---|---|
| SkillBridgeError | Base application exception |
| InvalidInputError | Invalid user input |
| RecordNotFoundError | Missing database records |
| CourseFullError | Course capacity reached |
| DuplicateEnrolmentError | Duplicate course request |
| SkillIncreaseError | Unauthorized skill increase |
| InvalidLevelError | Invalid competency level |
| InvalidTransitionError | Invalid enrolment transition |
| ConflictError | Conflicting operations |
| DatabaseError | Database connectivity or execution failure |

</details>

<details>
<summary><strong>📁 Utility Folder — Database Connectivity</strong></summary>

| Filename | Description |
|---|---|
| property_reader.py | Reads configuration from INI files. |
| db_connection.py | Manages SQL Server and MongoDB connections. |
| scripts.py | Executes database initialization scripts. |

### Concepts Implemented

- Configuration management
- Static methods
- Context managers
- Connection handling
- Transaction management
- Commit and rollback
- Resource cleanup

</details>

<details>
<summary><strong>📁 Main Folder — Application Interface</strong></summary>

| Filename | Description |
|---|---|
| main_module.py | Main application entry point. |
| console.py | Input validation and formatted console output. |
| setup_database.py | Database initialization. |
| check_connections.py | Database connectivity verification. |
| verify_database.py | SQL verification execution. |
| entity_demo.py | Entity demonstration. |
| seed_mangodb.py | Optional MongoDB activity data generation. |

</details>

---

## 🗄️ Database Design

### SQL Server Database

**Database Name:** `SkillBridgeDB`

The relational database is designed using Third Normal Form (3NF) to reduce redundancy and maintain data consistency.

| Table | Purpose |
|---|---|
| employees | Employee master information |
| roles | Organizational job roles |
| skills | Technical competencies |
| role_skills | Required role competencies |
| employee_skills | Current employee competencies |
| courses | Training courses |
| course_skills | Course improvement mappings |
| enrolments | Employee course participation |
| ActivityOutbox | Pending MongoDB activity events |

### Database Summary

| Database Component | Count |
|---|---:|
| Domain Tables | 8 |
| Integration Support Tables | 1 |
| Total SQL Tables | 9 |
| Foreign Keys | 9 |
| Dedicated Junction Tables | 3 |
| Composite Primary Keys | 3 |
| SQL Views | 2 |
| Analytical Reports | 3 |
| SQL Verification Checks | 25 |

---

## 🔗 Entity Relationship Diagram

```mermaid
erDiagram

    ROLES ||--o{ EMPLOYEES : assigns
    ROLES ||--o{ ROLE_SKILLS : requires
    SKILLS ||--o{ ROLE_SKILLS : defines

    EMPLOYEES ||--o{ EMPLOYEE_SKILLS : possesses
    SKILLS ||--o{ EMPLOYEE_SKILLS : measures

    COURSES ||--o{ COURSE_SKILLS : improves
    SKILLS ||--o{ COURSE_SKILLS : develops

    EMPLOYEES ||--o{ ENROLMENTS : requests
    COURSES ||--o{ ENROLMENTS : contains

    EMPLOYEES {
        int employee_id PK
        string employee_name
        string email UK
        string department
        int role_id FK
    }

    ROLES {
        int role_id PK
        string role_name UK
        string description
    }

    SKILLS {
        int skill_id PK
        string skill_name UK
        string description
    }

    ROLE_SKILLS {
        int role_id PK, FK
        int skill_id PK, FK
        int required_level
    }

    EMPLOYEE_SKILLS {
        int employee_id PK, FK
        int skill_id PK, FK
        int current_level
    }

    COURSES {
        int course_id PK
        string course_name UK
        string description
        int capacity
        int duration_hours
    }

    COURSE_SKILLS {
        int course_id PK, FK
        int skill_id PK, FK
        int improvement_level
    }

    ENROLMENTS {
        int enrolment_id PK
        int employee_id FK
        int course_id FK
        datetime enrolment_date
        datetime completion_date
        string status
    }
```

### Database Relationships

| Entity | Relationship | Entity |
|---|---|---|
| Role | One-to-Many | Employee |
| Role | Many-to-Many | Skill |
| Employee | Many-to-Many | Skill |
| Course | Many-to-Many | Skill |
| Employee | Many-to-Many | Course |

The ActivityOutbox table operates independently of the eight domain entities and supports reliable activity synchronization with MongoDB.

### Database Constraints

- PRIMARY KEY
- FOREIGN KEY
- UNIQUE
- NOT NULL
- CHECK
- DEFAULT
- Composite Primary Keys
- Identity Columns
- Indexes

---

## 📋 Functional Requirements

| ID | Functional Requirement | Status |
|---|---|---|
| FR1 | Maintain skills, roles and required skill levels. | ✅ Implemented |
| FR2 | Maintain employee skill levels. | ✅ Implemented |
| FR3 | Calculate employee skill gaps against target roles. | ✅ Implemented |
| FR4 | Manage courses, skill mappings and seat-limited enrolments. | ✅ Implemented |
| FR5 | Record completion and improve employee skill levels. | ✅ Implemented |

---

## 📏 Business Rules

| Rule | Description | Exception |
|---|---|---|
| BR1 | A full course places new requests on the waitlist. | CourseFullError |
| BR2 | Duplicate enrolments are prohibited. | DuplicateEnrolmentError |
| BR3 | Existing skill levels increase through related course completion. | SkillIncreaseError |
| BR4 | Skill levels must be between 1 and 5. | InvalidLevelError |

---

## 🔄 Enrolment Lifecycle

```mermaid
stateDiagram-v2

    [*] --> Enrolled : Seat Available
    [*] --> Waitlisted : Course Full

    Waitlisted --> Enrolled : Seat Available
    Waitlisted --> Dropped : Withdraw Request

    Enrolled --> Completed : Complete Course
    Enrolled --> Dropped : Drop Course

    Completed --> [*]
    Dropped --> [*]
```

### Additional Business Logic

- Automatic FIFO waitlist promotion.
- Duplicate enrolment prevention.
- Course capacity validation.
- Automatic skill improvement.
- Maximum competency level of five.
- Transactional course completion.
- Automatic rollback on transaction failure.

---

## 📈 Skill-Gap Calculation

The application calculates the difference between required and current competency levels.

```text
Skill Gap = MAX(0, Required Level - Current Level)

Total Gap Score = SUM(Individual Skill Gaps)
```

### Sample Employee

**Employee:** Arun Kumar

**Target Role:** Python Developer

| Skill | Current Level | Required Level | Gap |
|---|---:|---:|---:|
| Python | 3 | 5 | 2 |
| SQL | 2 | 4 | 2 |
| MongoDB | 1 | 3 | 2 |
| **Total** | | | **6** |

### After Completing Advanced Python

| Skill | Previous Level | Updated Level | Remaining Gap |
|---|---:|---:|---:|
| Python | 3 | 5 | 0 |
| SQL | 2 | 4 | 0 |
| MongoDB | 1 | 1 | 2 |
| **Total** | | | **2** |

```mermaid
flowchart LR

    A["Initial Gap Score: 6"]
    B["Advanced Python Course"]
    C["Course Completion"]
    D["Updated Gap Score: 2"]

    A --> B
    B --> C
    C --> D

    style A fill:#DC2626,color:#fff
    style B fill:#2563EB,color:#fff
    style C fill:#00897B,color:#fff
    style D fill:#15803D,color:#fff
```

The sample scenario demonstrates a reduction in skill gap from 6 to 2.

---

## 🍃 MongoDB Integration

| Property | Value |
|---|---|
| Database | SkillBridgeLog |
| Collection | activity_log |
| Python Library | pymongo |
| Timestamp Format | UTC |
| Integration Pattern | Transactional Outbox |

MongoDB stores activity documents describing successful application operations.

### Activity Logging Workflow

```mermaid
flowchart TD

    A["User Operation"]
    B["Business Validation"]
    C["SQL Transaction"]
    D["ActivityOutbox"]
    E["Commit Transaction"]
    F["Activity DAO"]
    G[("MongoDB Activity Log")]
    H["Remove Delivered Event"]
    I["Retain Event for Retry"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F -->|Success| G
    G --> H
    F -->|Failure| I
    I --> F

    style G fill:#15803D,color:#fff
    style D fill:#2563EB,color:#fff
    style I fill:#D97706,color:#fff
```

### Example Activity Document

```json
{
  "_id": "example-event-uuid",
  "operation": "skill_gap",
  "record_id": 1,
  "actor": "Demo User",
  "timestamp": {
    "$date": "2026-12-21T10:00:00Z"
  },
  "details": {
    "role_id": 1,
    "score": 6
  }
}
```

This document is an illustrative example of the stored structure.

### Supported MongoDB Operations

- Insert activity documents.
- Retrieve recent activities.
- Search using record ID.
- Search using UTC date range.
- Aggregate operation counts.
- Retry pending activity delivery.
- Prevent duplicate event delivery using unique identifiers.

<details>
<summary><strong>View MongoDB Queries</strong></summary>

#### Retrieve all activities

```javascript
db.activity_log.find()
```

#### Search by record ID

```javascript
db.activity_log.find({
    record_id: 1
})
```

#### Search by operation

```javascript
db.activity_log.find({
    operation: "skill_gap"
})
```

#### Aggregate activity counts

```javascript
db.activity_log.aggregate([
    {
        $group: {
            _id: "$operation",
            count: { $sum: 1 }
        }
    },
    {
        $sort: {
            _id: 1
        }
    }
])
```

</details>

---

## 📊 Analytical Reports

The application implements three mandatory SQL reports using joins, grouping, views and aggregate functions.

| Report ID | Report Name | Menu |
|---|---|---:|
| R1 | Skill Gap per Employee | 13 |
| R2 | Course Completion Rate | 14 |
| R3 | Most Required Skills | 15 |

<details>
<summary><strong>R1 — Skill Gap per Employee</strong></summary>

Expected results using the original sample data.

| Employee | Role | Gap Score |
|---|---|---:|
| Divya Sharma | Python Developer | 7 |
| Arun Kumar | Python Developer | 6 |
| Rahul Kumar | Cloud Engineer | 5 |
| Vijay Kumar | Full Stack Developer | 5 |
| Sneha Reddy | Database Developer | 4 |
| Priya Sharma | Data Analyst | 3 |

</details>

<details>
<summary><strong>R2 — Course Completion Rate</strong></summary>

```text
Completion Rate =
(Completed Enrolments / Total Enrolment Requests) × 100
```

| Course | Initial Completion Rate |
|---|---:|
| Advanced Python | 33.33% |
| SQL Masterclass | 0.00% |
| MongoDB Essentials | 33.33% |
| AWS Cloud Fundamentals | 33.33% |
| Git and Web Development | 33.33% |

</details>

<details>
<summary><strong>R3 — Most Required Skills</strong></summary>

| Skill | Roles Requiring | Average Required Level |
|---|---:|---:|
| Python | 4 | 4.00 |
| SQL | 4 | 4.25 |
| MongoDB | 2 | 3.50 |
| Git | 2 | 4.00 |
| AWS | 1 | 5.00 |
| JavaScript | 1 | 5.00 |

</details>

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.13
- Microsoft SQL Server
- Microsoft ODBC Driver 18 or 17
- MongoDB Community Server
- MongoDB Compass (optional)
- SQL Server Management Studio (optional)
- Git
- Visual Studio Code

### Step 1 — Clone the Repository

```bash
git clone https://github.com/SARANKUMARB123/SkillBridge.git
```

```powershell
Set-Location SkillBridge
```

If the application is inside the nested SkillBridge directory, enter it before executing the remaining commands.

```powershell
if (Test-Path ".\SkillBridge\requirements.txt") {
    Set-Location SkillBridge
}
```

### Step 2 — Create Virtual Environment

```powershell
python -m venv .venv
```

### Step 3 — Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation is restricted, use the virtual environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4 — Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Requirements

```text
pyodbc>=5.2,<6
pymongo>=4.10,<5
pytest>=8,<10
```

### Step 5 — Configure Database

Create the local configuration from the example template.

```powershell
if (-not (Test-Path config.ini)) {
    Copy-Item config.example.ini config.ini
}
```

<details>
<summary><strong>View sample config.ini</strong></summary>

```ini
[sqlserver]
driver = ODBC Driver 18 for SQL Server
hostname = localhost
port =
database = SkillBridgeDB
trusted_connection = yes
username =
password =
encrypt = yes
trust_server_certificate = yes

[mongodb]
uri = mongodb://127.0.0.1:27017
database = SkillBridgeLog
```

Update the SQL Server instance name according to the local environment.

</details>

> [!IMPORTANT]
> Keep actual database credentials and private configuration files outside Git tracking.

### Step 6 — Initialize Database

```powershell
python -m main.setup_database
```

### Step 7 — Verify Connectivity

```powershell
python -m main.check_connections
```

### Step 8 — Verify SQL Database

```powershell
python -m main.verify_database
```

### Step 9 — Generate MongoDB Demonstration Data

```powershell
python -m main.seed_mangodb
```

This optional script generates 20 additional activity documents through successful application operations when the original sample records are available.

### Step 10 — Launch Application

```powershell
python -m main.main_module
```

---

## 🖥️ Console Application

```text
======================================================================
                SKILLBRIDGE | Skill-Gap and Upskilling
======================================================================

 MASTER DATA                         LEARNING MANAGEMENT

  1 Manage Employees                  6 Manage Courses
  2 Manage Roles                      7 Map Courses to Skills
  3 Manage Skills                     8 Analyse Employee Skill Gap
  4 Role Skill Requirements           9 Enrol Employee in Course
  5 Manage Employee Skills           10 Complete Course
                                     11 Drop Course
 REPORTS                             12 View Enrolments

 13 Skill Gap per Employee
 14 Course Completion Rate          ACTIVITY LOG
 15 Most Required Skills
                                     16 View Recent Activity
                                     17 Search by Record ID
  0 Exit                             18 Search by UTC Date Range
                                     19 Activity Operation Counts

======================================================================
Choice >
```

---

## 🧪 Testing and Quality Assurance

The application uses Python's unittest framework to validate entities, business rules, database integration and exception handling.

### Reference Test Results

| Testing Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Entity Unit Tests | 16 | 16 | 0 |
| Business Rule Unit Tests | 13 | 13 | 0 |
| Integration Tests | 24 | 24 | 0 |
| SQL Verification Checks | 25 | 25 | 0 |
| **Combined Checks** | **78** | **78** | **0** |

These results were recorded in the reference implementation's verification environment. Local execution results should be captured separately.

### Test Distribution

```mermaid
pie title SkillBridge Test Coverage Distribution
    "Entity Unit Tests" : 16
    "Business Rule Tests" : 13
    "Integration Tests" : 24
    "SQL Verification Checks" : 25
```

### Execute Unit Tests

```powershell
python -m unittest discover -v
```

### Execute Integration Tests

```powershell
python -m tests.live_checks -v
```

### Execute SQL Verification

```powershell
python -m main.verify_database
```

> [!NOTE]
> Integration tests require running SQL Server and MongoDB services and permission to create and remove isolated test databases.

> [!IMPORTANT]
> Execute SQL baseline verification before modifying the original sample data through the application.

### Mandatory Test Scenarios

| Test ID | Scenario |
|---|---|
| TC01 | Course capacity and automatic waitlisting |
| TC02 | Duplicate enrolment prevention |
| TC03 | Skill improvement restrictions |
| TC04 | Skill-level boundary validation |
| TC05 | Enrolment lifecycle and skill-gap calculation |
| TC06 | Analytical report verification |
| TC07 | Invalid record identification |
| TC08 | Empty and invalid input validation |

---

## 🎬 Application Demonstration

<details>
<summary><strong>Scenario A1 — Course Waitlisting and Duplicate Prevention</strong></summary>

### Sample Input

```text
Choice > 9
Employee ID > 1
Course ID > 2
```

### Expected Output

```text
Course full. Waitlisted successfully.
```

Repeat the same request.

```text
Choice > 9
Employee ID > 1
Course ID > 2
```

### Expected Output

```text
Duplicate refused. This employee already requested this course.
```

</details>

<details>
<summary><strong>Scenario A2 — Skill Improvement After Course Completion</strong></summary>

### Initial Assessment

```text
Choice > 8
Employee ID > 1
Target role ID > 1

Gap score = 6
```

### Complete Course

```text
Choice > 10
Employee ID > 1
Course ID > 1
```

### Expected Output

```text
Completed enrolment 1.
Skill 1   3 -> 5
Skill 2   2 -> 4
```

### Updated Assessment

```text
Choice > 8
Employee ID > 1
Target role ID > 1

Gap score = 2
```

</details>

---

## 📅 Agile Sprint Planning

The project follows three cumulative development sprints over ten working days.

```mermaid
flowchart LR

    A["Sprint 1<br/>Database and Domain Model<br/>Days 1-3"]
    B["Sprint 2<br/>Data Access and Business Logic<br/>Days 4-7"]
    C["Sprint 3<br/>Application Testing and Delivery<br/>Days 8-10"]

    A --> B
    B --> C

    style A fill:#17365D,color:#fff
    style B fill:#00897B,color:#fff
    style C fill:#15803D,color:#fff
```

### Technical Implementation Summary

| Sprint | Duration | Technical Tasks | Reference Implementation |
|---|---|---:|---|
| Sprint 1 | Days 1–3 | 10 | ✅ Completed |
| Sprint 2 | Days 4–7 | 16 | ✅ Completed |
| Sprint 3 | Days 8–10 | 14 | ✅ Completed |
| **Total** | **10 Days** | **40** | **Implemented** |

The task counts represent the project work breakdown. Jira history, trainer approval and final submission are tracked separately.

```mermaid
pie title Technical Tasks by Sprint
    "Sprint 1" : 10
    "Sprint 2" : 16
    "Sprint 3" : 14
```

<details>
<summary><strong>✅ Sprint 1 — Database and Domain Model</strong></summary>

- [x] Requirement analysis
- [x] Project structure
- [x] ER diagram
- [x] Database normalization
- [x] Database creation
- [x] Database constraints
- [x] Sample data insertion
- [x] Analytical SQL queries
- [x] Entity class implementation
- [x] Database verification scripts

**Git milestone:** `sprint-1`

</details>

<details>
<summary><strong>✅ Sprint 2 — Data Access and Business Logic</strong></summary>

- [x] Configuration management
- [x] SQL Server connectivity
- [x] MongoDB connectivity
- [x] Abstract service interface
- [x] Master-data CRUD operations
- [x] Role-skill mapping
- [x] Employee assessments
- [x] Skill-gap calculation
- [x] Course-skill mapping
- [x] Course enrolment
- [x] Business-rule enforcement
- [x] Enrolment lifecycle
- [x] Automatic skill improvement
- [x] Transaction management
- [x] Custom exceptions
- [x] Activity logging DAO

**Git milestone:** `sprint-2`

</details>

<details>
<summary><strong>✅ Sprint 3 — Application, Testing and Delivery</strong></summary>

- [x] Console application development
- [x] Application module integration
- [x] Input validation
- [x] Exception integration
- [x] Analytical reports integration
- [x] Activity log menu
- [x] MongoDB demonstration script
- [x] Entity unit tests
- [x] Business-rule unit tests
- [x] Database integration tests
- [x] Reference test verification
- [x] Business scenario demonstration
- [x] Code review and documentation
- [x] README preparation

**Git milestone:** `sprint-3`

</details>

---

## 📦 Project Deliverables

The following deliverables are mapped to the original Hexaware capstone requirements.

| No. | Deliverable | Sprint |
|---:|---|---|
| 1 | ER diagram and SQL scripts | Sprint 1 |
| 2 | Entity classes | Sprint 1 |
| 3 | Configuration, property reader and connection classes | Sprint 2 |
| 4 | Service interface and parameterized implementation | Sprint 2 |
| 5 | User-defined exceptions | Sprint 2 |
| 6 | MongoDB activity logging and aggregation | Sprint 2–3 |
| 7 | Menu-driven MainModule | Sprint 3 |
| 8 | Minimum 15 passing unit tests | Sprint 3 |
| 9 | README and execution instructions | Sprint 3 |
| 10 | Layered architecture and naming conventions | All Sprints |
| 11 | GitHub repository or ZIP submission | Sprint 3 |

### Execution Evidence

The project documentation should include actual execution screenshots of:

- Database connectivity.
- SQL verification results.
- Employee management.
- Skill-gap analysis.
- Course enrolment.
- Duplicate enrolment rejection.
- Course completion.
- Automatic skill improvement.
- Analytical reports.
- MongoDB activity documents.
- MongoDB aggregation.
- Unit and integration testing.

Screenshot directory:

```text
docs/screenshots/
```

---

## 🔐 Security and Data Integrity

- Parameterized SQL queries.
- Database transaction management.
- Automatic rollback on transaction failure.
- Input validation.
- Database constraint enforcement.
- Configuration-based database connectivity.
- Duplicate enrolment prevention.
- Resource cleanup using context managers.
- Private configuration excluded from Git tracking.
- UUID-based activity document identification.

---

## 🧠 Python Concepts Implemented

| Concept | Application |
|---|---|
| Classes and Objects | Domain entities |
| Encapsulation | Properties and backing attributes |
| Inheritance | Service implementation and custom exceptions |
| Abstraction | Abstract service interface |
| Polymorphism | Service method implementation |
| Constructors | Entity initialization |
| Lists | Database result processing |
| Dictionaries | Activity documents and table metadata |
| Tuples | Database parameters and grouped values |
| Loops | Interactive menu |
| Conditional Statements | Business validation |
| Exception Handling | Application error management |
| Context Managers | Database connection lifecycle |
| Static Methods | Database utilities |
| File Handling | Configuration and SQL scripts |
| Unit Testing | Automated functionality verification |

---

## 📝 Assumptions and Design Decisions

1. Each employee is assigned one organizational role.
2. Employees can perform skill-gap analysis against a different target role.
3. Skill levels range from 1 to 5.
4. Unassessed skills are treated as zero during gap calculation.
5. Skill-gap values cannot become negative.
6. Only active enrolments occupy course seats.
7. Completed and dropped enrolments are terminal states.
8. Duplicate enrolments are prohibited across all enrolment statuses.
9. Initial skill assessments and downward corrections are permitted.
10. Existing skill improvements require related course completion.
11. Activity timestamps are stored in UTC.
12. Waitlist promotion follows FIFO order.
13. Course completion rates include all enrolment requests in the denominator.
14. SQL Server stores relational data, while MongoDB stores activity documents.
15. The operator's entered name is used for activity identification.

---

## 🚀 Future Enhancements

- Web-based learning dashboard.
- REST API integration.
- User authentication.
- Role-based access control.
- AI-powered course recommendations.
- Employee progress notifications.
- Advanced learning analytics.
- HR management system integration.
- Docker containerization.
- Cloud deployment.
- Continuous integration and deployment.
- Database performance and scalability testing.

---

## 🤖 AI Assistance Disclosure

OpenAI ChatGPT was used as a development assistant for requirements analysis, database design, Python implementation, debugging, test preparation and technical documentation.

The project author is responsible for reviewing, understanding, validating and explaining the implementation during the technical evaluation.

---

## 🏆 Conclusion

SkillBridge demonstrates the practical application of Python programming, object-oriented design, relational database management, MongoDB integration, business-rule validation, exception handling and automated software testing.

The project provides a modular foundation for employee competency assessment and organizational workforce development.

---

<div align="center">

## 👨‍💻 Developer

### Saran Kumar B

**Python Foundation Training**

**Hexaware Capstone Project**

[![GitHub](https://img.shields.io/badge/GitHub-SARANKUMARB123-181717?style=for-the-badge&logo=github)](https://github.com/SARANKUMARB123)

[View Project Repository](https://github.com/SARANKUMARB123/SkillBridge)

---

**SkillBridge | Connecting Skills with Opportunities**

</div>

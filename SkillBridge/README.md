SkillBridge – Skill-Gap and Upskilling Learning Platform
Python Foundation Training | Hexaware Capstone Project
Domain: Education / HR Technology / Workforce Reskilling  
Application type: Layered, database-backed console application  
Technology track: Python 3.13, Microsoft SQL Server and MongoDB  
Development approach: Three cumulative sprints over 10 working days
Contents
Project overview
Objectives and scope
Technology stack
Architecture and project structure
Database design
Functional requirements
Business rules and assumptions
SQL reports
MongoDB activity logging
Installation and configuration
Running the application
Exception handling and code quality
Testing and expected results
Ten-minute demonstration
Sprint plan and outcomes
Deliverables and evidence
Version control and submission
Evaluation criteria
Limitations and future enhancements
AI assistance and conclusion
1. Project overview
SkillBridge is an employee learning and development platform that helps organizations identify the gap between employees' existing competencies and the competencies required by their job roles. A learning and development (L&D) team defines roles and their skill requirements, records employee skill levels, manages training courses, tracks enrolments and records learning outcomes.
The application uses SQL Server for relational business data and MongoDB for activity logging. All interaction takes place through a keyboard-driven console menu. A graphical user interface, web application and REST API are outside the mandatory project scope.
Business problem
Organizations may lack a centralized understanding of the skills their employees need for existing or future roles. Generic training may not address individual learning needs. Manual assessment, enrolment and tracking can also lead to inconsistent records and limited reporting.
Proposed solution
Maintain centralized employee, role, skill and course information.
Compare an employee's current skill levels with a target role's requirements.
Map courses to the competencies they improve.
Manage course seats, waitlists, completions and drops.
Update employee skills when related courses are completed.
Provide SQL reports that support training planning.
Record successful application operations in MongoDB for traceability.
Business actors
Actor	Typical responsibilities
Employee	Review skill gaps, request training and review enrolment status.
Manager	Understand employee competencies, role requirements and training priorities.
L&D Admin	Maintain master data, assessments, course mappings, enrolments and reports.
These are business actors from the case study. The console accepts an actor name for logging; it does not implement authenticated accounts or enforce separate role permissions.
2. Objectives and scope
The project addresses the learning outcomes of the capstone brief:
Design a normalized relational schema with primary keys, foreign keys and junction tables.
Apply Python control flow, loops and collections (lists, dictionaries and tuples).
Model real-world entities using encapsulation, constructors and properties.
Apply abstraction through an abstract service base class and reusable implementations.
Connect to SQL Server and execute parameterized CRUD operations.
Integrate a MongoDB activity collection through a separate DAO.
Enforce business rules with user-defined exceptions.
Validate application input, handle errors and verify behavior through unit and integration tests.
Deliver the solution in three sprints with a final demonstration and documented evidence.
3. Technology stack
Technology	Role in SkillBridge
Python 3.13	Application language specified in the Python track.
Microsoft SQL Server / T-SQL	Relational persistence, constraints, views, transactions and reporting.
SQL Server Management Studio (SSMS)	Optional SQL administration and script verification.
MongoDB Community Server or reachable MongoDB instance	Activity document storage and aggregation.
MongoDB Compass	Optional visual inspection of databases and documents.
pyodbc	SQL Server connectivity and parameter binding.
pymongo	MongoDB connectivity, document queries and aggregation.
ODBC Driver 18 or 17 for SQL Server	Installed system-level database driver; configuration must match the driver present.
abc.ABC, collections, contextlib, configparser, datetime, uuid	Abstraction, reusable processing, connection management, configuration and event metadata.
unittest	Unit and database integration tests.
pytest	Optional additional test runner listed in requirements.
VS Code, Git, GitHub	Development and version control / submission.
The project has no monetary fields or financial calculations. If monetary functionality is introduced later, use `decimal.Decimal` rather than floating-point values, as required by the brief.
4. Architecture and project structure
The system follows a layered architecture. Entity classes hold domain data; the DAO/service layer is responsible for business logic and persistence. The main module handles user interaction and displays results and exceptions.
```mermaid
flowchart TD
    U[Employee / Manager / L&D Admin] --> M[MainModule and Console]
    M --> I[LearningService: abstract contract]
    I --> S[LearningServiceImpl]
    S --> V[Business rules and entity models]
    S --> D[DBConnection / pyodbc]
    D --> SQL[(SQL Server: SkillBridgeDB)]
    SQL --> O[ActivityOutbox]
    O --> A[ActivityDAO]
    A --> C[MongoConnection / pymongo]
    C --> MDB[(MongoDB: SkillBridgeLog)]
    M --> A
    P[PropertyReader / config.ini] --> D
    P --> C
```
Directory structure
```text
SkillBridge/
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
├── dao/
│   ├── __init__.py
│   ├── catalog.py
│   ├── rules.py
│   ├── learning_service.py
│   ├── learning_service_impl.py
│   └── activity_dao.py
├── exception/
│   ├── __init__.py
│   └── errors.py
├── util/
│   ├── __init__.py
│   ├── property_reader.py
│   ├── db_connection.py
│   └── scripts.py
├── main/
│   ├── __init__.py
│   ├── main_module.py
│   ├── console.py
│   ├── setup_database.py
│   ├── check_connections.py
│   ├── verify_database.py
│   ├── entity_demo.py
│   └── seed_mangodb.py          # optional demonstration script
├── tests/
│   ├── __init__.py
│   ├── test_entities.py
│   ├── test_rules.py
│   └── live_checks.py
├── sql/
│   ├── 00_database.sql
│   ├── 01_tables.sql
│   ├── 02_sample_data.sql
│   ├── 03_reports.sql
│   ├── 04_verify_database.sql
│   └── 05_activity_outbox.sql
├── docs/
│   ├── ER_diagram.md
│   ├── ER_diagram.svg
│   ├── ER_diagram.dot
│   ├── sprint_review.md
│   └── screenshots/
├── evidence/
├── config.example.ini
├── config.ini                  # private; do not commit
├── requirements.txt
├── .gitignore
└── README.md
```
The optional seed script was added during MongoDB demonstration preparation; it is not part of the mandatory brief. If it is named `seed_mongodb.py` locally, use that module name instead. The documentation and evidence folders are intended to contain the finished artifacts and actual execution captures; verify them before submission.
File-by-file responsibilities
File / package	Purpose
`entity/employee.py`, `role.py`, `skill.py`	Employee and master-data entity models.
`entity/role_skill.py`	Role-to-skill required level.
`entity/employee_skill.py`	Employee-to-skill assessed level.
`entity/course.py`	Course information, seat capacity and duration.
`entity/course_skill.py`	Course-to-skill improvement mapping.
`entity/enrolment.py`	Enrolment identifiers, status and dates.
`dao/catalog.py`	Shared table metadata and fixed SQL identifier mappings.
`dao/rules.py`	Business rules, input checks, level and lifecycle validation.
`dao/learning_service.py`	Abstract service contract for required operations.
`dao/learning_service_impl.py`	Parameterized SQL operations, transaction logic, skill-gap analysis, enrolments and reports.
`dao/activity_dao.py`	Writes, searches and aggregates MongoDB activity events; retries pending outbox events.
`exception/errors.py`	Base exception and specific input, business and database exceptions.
`util/property_reader.py`	Reads INI files and constructs SQL connection settings.
`util/db_connection.py`	Static SQL connection management, transaction context, MongoDB helper and cleanup.
`util/scripts.py`	Reads and executes T-SQL batches and initializes a compatible database.
`main/main_module.py`	MainModule with loop-driven console menu, user input and exception handling.
`main/console.py`	Reusable keyboard validation and tabular output.
`main/setup_database.py`	Database initialization and safe updates to supporting objects.
`main/check_connections.py`	SQL Server and MongoDB connection checks.
`main/verify_database.py`	Executes SQL baseline verification.
`main/entity_demo.py`	Entity construction and property demonstrations.
`main/seed_mangodb.py`	Optional generator of 20 real service activity events using read/report operations.
`tests/test_entities.py`	Entity construction and properties.
`tests/test_rules.py`	Core validation and business-rule unit tests.
`tests/live_checks.py`	Isolated live SQL and MongoDB integration tests.
`__init__.py`	Initializes each Python package and supports imports.
`config.example.ini`, `config.ini`	Reusable template and private local settings.
`requirements.txt`, `.gitignore`, `README.md`	Dependencies, ignored files and project documentation.
Object-oriented programming concepts
Encapsulation: underscore-prefixed fields exposed through `@property` getters and setters.
Constructors: `__init__` default arguments support no-argument construction and parameterized initialization.
Abstraction: `LearningService` declares a contract using `abc.ABC`.
Inheritance and polymorphism: the concrete service implements the abstract contract; exceptions form a hierarchy under `SkillBridgeError`.
Separation of concerns: domain entities contain data, while business operations and database rules belong in the service layer.
Reusability: shared catalog functions, validators, connection helpers and console formatting.
5. Database design
SQL Server database: `SkillBridgeDB`
Eight domain tables represent every entity in the original brief. An additional infrastructure table, `ActivityOutbox`, supports reliable MongoDB delivery.
Table	Key(s)	Purpose
roles	role_id (PK)	Organizational job roles.
employees	employee_id (PK), role_id (FK)	Employee details and assigned role.
skills	skill_id (PK)	Competency catalog.
role_skills	role_id + skill_id (composite PK/FKs)	Required level per role and skill.
employee_skills	employee_id + skill_id (composite PK/FKs)	Current assessed skill level.
courses	course_id (PK)	Training programme, capacity and duration.
course_skills	course_id + skill_id (composite PK/FKs)	Training-to-skill improvement mapping.
enrolments	enrolment_id (PK), employee_id and course_id (FKs)	Course requests, status and dates; unique employee/course pair.
ActivityOutbox	event_id (PK)	Pending JSON activity payload until delivery to MongoDB.
ER diagram
```mermaid
erDiagram
    ROLES ||--o{ EMPLOYEES : assigns
    ROLES ||--o{ ROLE_SKILLS : requires
    SKILLS ||--o{ ROLE_SKILLS : defines
    EMPLOYEES ||--o{ EMPLOYEE_SKILLS : possesses
    SKILLS ||--o{ EMPLOYEE_SKILLS : measures
    COURSES ||--o{ COURSE_SKILLS : improves
    SKILLS ||--o{ COURSE_SKILLS : targets
    EMPLOYEES ||--o{ ENROLMENTS : requests
    COURSES ||--o{ ENROLMENTS : receives
```
The ER diagram covers all eight domain entities. The outbox is infrastructure rather than a ninth business entity; it stores serialized event payloads and does not have a direct foreign-key relationship with the domain tables.
Separate ER diagram artifacts for submission: `docs/ER_diagram.svg`, `docs/ER_diagram.md` and `docs/ER_diagram.dot` (include the available files and verify that they open).
Normalization and database integrity
The schema separates independent master entities and uses junction tables for many-to-many relationships. It is designed for Third Normal Form (3NF): attributes are atomic, junction-table attributes depend on the complete key, and reusable master descriptions are kept outside transaction and mapping tables.
Primary and foreign keys enforce identity and relationships.
UNIQUE constraints prevent duplicate master identifiers such as role/skill/course names and employee email addresses.
A unique employee/course pair protects against duplicate enrolments.
NOT NULL and CHECK constraints protect required values, positive capacities/durations, valid levels and enrolment status/date consistency.
The enrolment seat index supports capacity queries.
Course completion changes the enrolment status and employee skill records in one SQL transaction. A failed operation rolls back its changes.
SQL Server data and activity outbox events commit together.
Sample data
The reference fresh database contains:
Table	Seed row count
roles	5
employees	6
skills	6
courses	5
role_skills	14
employee_skills	17
course_skills	7
enrolments	15
This satisfies the minimum of five rows per master table and 15 rows in the primary transaction table. These are original seed counts, not permanent counts after application use.
Sample employees: Arun Kumar, Priya Sharma, Rahul Kumar, Sneha Reddy, Vijay Kumar and Divya Sharma. Sample skills: Python, SQL, MongoDB, AWS, Git and JavaScript.
SQL scripts
Script	Purpose
`00_database.sql`	Creates the relational database if absent.
`01_tables.sql`	Defines all eight normalized domain tables and constraints.
`02_sample_data.sql`	Inserts initial sample data into a fresh schema.
`03_reports.sql`	Creates two reporting views and three report SELECT batches.
`04_verify_database.sql`	Performs 25 SQL baseline and integrity checks.
`05_activity_outbox.sql`	Creates the activity outbox and enrolment seat index if needed.
6. Functional requirements
ID	Requirement from brief	Implementation / menu
FR1	Maintain skills, roles and skill levels required by each role.	2, 3 and 4: role and skill CRUD and role-skill mappings.
FR2	Maintain employee skill levels.	1 and 5: employee CRUD and skill assessments.
FR3	Show employee skill gap for a target role.	8: target-role skill-gap analysis.
FR4	Manage courses mapped to skills and enrol employees with a seat limit.	6, 7, 9 and 12: course CRUD, mappings, enrolment and status inspection.
FR5	Record course completion and raise employee skill levels.	10: transactional completion and automatic skill improvement.
Additional features include dropping requests, FIFO waitlist promotion, reporting, activity search and activity counts.
7. Business rules and assumptions
ID	Rule	Implementation
BR1	When a course is full, a new enrolment goes to a waitlist.	Count active seats in a protected transaction; commit a Waitlisted row, then issue a handled CourseFullError notice.
BR2	An employee cannot enrol twice in the same course.	Validate existing requests and enforce a unique employee/course pair; raise DuplicateEnrolmentError.
BR3	A skill level can only increase when a related course is completed.	Reject direct increases to an existing assessment through SkillIncreaseError; update mapped skills on completion.
BR4	Skill levels must be between 1 and 5.	Validate integer bounds in the service and database; raise InvalidLevelError for invalid values.
Enrolment lifecycle
```mermaid
stateDiagram-v2
    [*] --> Enrolled: Seat available
    [*] --> Waitlisted: Course full
    Waitlisted --> Enrolled: Seat becomes available
    Waitlisted --> Dropped: Withdraw request
    Enrolled --> Completed: Finish course
    Enrolled --> Dropped: Drop course
    Completed --> [*]
    Dropped --> [*]
```
Only Enrolled records occupy active seats. On completion or drop, the available seat can be assigned to the first waiting employee (FIFO by enrolment ID). The optional waitlist promotion feature is implemented. Completed and Dropped are terminal states.
Skill-gap calculation
```text
Gap for each skill = max(0, required_level - current_level)
Total gap score    = sum of gaps for the target role
```
An unassessed skill is treated as 0 for calculations only; stored levels remain in the range 1–5.
Assumptions and design decisions
An employee has one assigned role, but gap analysis can compare that employee with any valid target role.
Initial assessments and same-level/downward corrections are allowed. Increasing an existing assessment requires course completion.
A related course adds its mapped improvement value to the employee's current level, capped at 5. Completing a mapped course can create an initial assessment for a previously unassessed skill.
An employee cannot request the same course again after completion or drop; the unique employee/course relationship applies to every status.
Existing waiting requests receive priority when seats become available. The reference fresh seed uses capacity 1 for course 5 to support its waiting record; a pre-existing Sprint 1 database is not silently reset.
Gap contributions are never negative; an employee exceeding one requirement does not cancel a shortfall in another skill.
The R2 denominator is all enrolment requests, including waitlisted and dropped records. A course without requests has a completion rate of zero.
The activity record ID is the related employee or master record ID as appropriate. List-wide operations use 0; reports use their report number, and enrolment/course details provide related identifiers.
The typed actor name is for audit identification, not verified identity or authorization.
Business rules are enforced through the service. Some cross-table rules cannot be guaranteed by simple SQL CHECK constraints alone; restrict direct database writes to authorized administration.
Sample data and activity logs are for training. Existing SQL records are preserved during compatible setup, and a MongoDB outage does not remove committed SQL business data.
8. SQL reports
The application uses SQL joins, grouping and aggregation to present three required reports. Two views support the reporting layer:
`dbo.vw_employee_skill_gap`
`dbo.vw_course_completion`
Report	Menu	Calculation
R1 – Skill gap per employee	13	Total positive gap against each employee's assigned role.
R2 – Completion rate per course	14	Completed enrolments divided by all requests, multiplied by 100.
R3 – Skills most required across roles	15	Number of distinct roles requiring a skill and average required level.
Example R3 result for the untouched sample data:
Skill	Roles requiring	Average required level
Python	4	4.00
SQL	4	4.25
MongoDB	2	3.50
Git	2	4.00
AWS	1	5.00
JavaScript	1	5.00
The original sample data produces R1 gap scores of Divya 7, Arun 6, Rahul 5, Vijay 5, Sneha 4 and Priya 3. Reports change as assessments, role requirements and enrolments change.
SQL batch requirement: `03_reports.sql` contains exactly five nonempty batches separated by `GO` on its own line: two view definitions followed by R1, R2 and R3. The service loads the final three batches as report queries. Do not append an extra PRINT, USE or comment-only batch. Verify with:
```powershell
python -c "from util.scripts import batches; print(len(batches('03_reports.sql')))"
```
Expected: `5`.
9. MongoDB activity logging
Database: `SkillBridgeLog`  
Collection: `activity_log`  
Python library: `pymongo`
Each successful service operation records an event containing an operation name, related record ID, actor, UTC timestamp and details subdocument. Successful read/report operations are also logged. Failed business requests are not recorded as successful operations. Setup and administrative checks are separate from business-operation logging.
Example document (illustrative)
```javascript
{
  "_id": "<generated UUID>",
  "operation": "skill_gap",
  "record_id": 1,
  "actor": "Demo User",
  "timestamp": ISODate("2026-12-21T10:00:00Z"),
  "details": {
    "role_id": 1,
    "score": 6
  }
}
```
The actual UUID, UTC timestamp and score are generated by the service. MongoDB stores the timestamp as a BSON date, enabling date-range queries.
Reliability and required MongoDB operations
The service executes a successful operation inside a SQL transaction.
Its event is added to SQL Server's ActivityOutbox in the same transaction.
After SQL commit, ActivityDAO attempts to deliver the event to MongoDB.
MongoDB receives an upsert keyed by event UUID; repeated delivery attempts do not create duplicate event documents.
After delivery, the pending SQL outbox row is removed.
If MongoDB is unavailable, the committed SQL operation is retained and an activity-delivery warning appears. The event remains pending for retry during a later successful service operation or activity-menu request.
Brief requirement	Implementation
Insert one document per successful operation	ActivityDAO queue and upsert.
Find by record ID	Menu 17; MongoDB find filter.
Find by date range	Menu 18; UTC date boundaries.
Count per operation type	Menu 19; MongoDB aggregation using $group and $sort.
Display log	Menu 16; recent activity.
Configuration	MongoDB URI and database name read from INI settings.
Generate demonstration data
Use the optional `main/seed_mangodb.py` added during the demonstration preparation:
```powershell
python -m main.seed_mangodb
```
The script performs eight list operations, six employee gap analyses and six report operations. On success it creates 20 additional activity documents without modifying domain assessments or enrolments. It assumes the original employees and roles exist, and that SQL Server and MongoDB are available. Repeated runs add new real activity events. The overall document count may exceed 20.
Alternatively, use menus 1–8 and 13–15 to generate read/report events directly.
Inspect activity in Compass
Connect to the URI from local configuration, refresh the databases, and open `SkillBridgeLog → activity_log`. The database and collection become visible after a successful write; they need not be manually populated with invented audit records.
Example Compass filters:
```javascript
{}
{"actor": "Demo User"}
{"operation": "skill_gap"}
{"record_id": 1}
{"operation": "report_R2"}
```
Example aggregation stages for the Aggregations tab:
```json
[
  { "$group": { "_id": "$operation", "count": { "$sum": 1 } } },
  { "$sort": { "_id": 1 } }
]
```
Use screenshots of the real stored documents, filtered results and application aggregation as MongoDB deliverables.
10. Installation and configuration
Prerequisites
Python 3.13 (training-track requirement).
Microsoft SQL Server and a configured database instance.
Microsoft ODBC Driver for SQL Server (match the name in configuration).
MongoDB Community Server running locally, or an accessible MongoDB instance.
VS Code or another Python IDE.
Git for version-control submission.
Optional SSMS and MongoDB Compass for database inspection.
Create and activate the virtual environment
In PowerShell, open the project root:
```powershell
cd "$HOME\Desktop\SkillBridge"
python --version

# Create only if the environment does not already exist
if (-not (Test-Path .venv)) {
    py -3.13 -m venv .venv
}

.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -c "import pyodbc; print(pyodbc.drivers())"
```
If script execution is blocked, either use a PowerShell process-only execution policy or call the interpreter directly:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1

# Alternative which does not require activation
.\.venv\Scripts\python.exe -m main.check_connections
```
Configure database settings
Use the existing config.ini if one is present. Otherwise:
```powershell
if (-not (Test-Path config.ini)) {
    Copy-Item config.example.ini config.ini
}
```
Example settings for local development:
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
Set hostname to the exact SQL Server name used in SSMS (for example, localhost or localhost\SQLEXPRESS).
For a named instance, usually leave port blank; set it only if using an explicit TCP endpoint.
Use the installed ODBC driver's exact name.
For SQL Server Authentication, set trusted_connection to no and enter the actual username/password in private settings.
The local example trusts the SQL Server certificate for development. Remote or production environments should validate a trusted certificate and use appropriately secured connections.
MongoDB Compass is a client, not the MongoDB server. Confirm that the database server is available.
PropertyReader reads the example, local config and optional config.local.ini, with later settings overriding earlier ones.
Never commit credentials, private config files, tokens or connection strings containing secrets.
Initialize the database and verify the connections
```powershell
python -m main.setup_database
python -m main.check_connections
python -m main.verify_database
```
Expected connection output format:
```text
SQL Server <version> OK | SkillBridgeDB | <count> enrolments
MongoDB OK | SkillBridgeLog | <count> activity documents
```
The setup helper creates and seeds a fresh database, or validates compatible existing tables and updates supporting views/outbox objects. It does not reinsert the original sample data into a populated database.
For manual installation into a fresh database, run 00_database.sql, then select SkillBridgeDB in SSMS and execute 01_tables.sql, 02_sample_data.sql, 03_reports.sql, 05_activity_outbox.sql and 04_verify_database.sql in that order. Do not re-run the table or seed scripts against existing data. Scripts 01–05 intentionally use the currently selected database so that isolated tests can use temporary database names.
Troubleshooting
Symptom	What to check
Command returns immediately without output	Save all files in VS Code (Ctrl+K, then S); check that the module is not empty and contains its entry point.
No module named pyodbc or pymongo	Install requirements using the activated project interpreter.
SQL connection fails	Confirm server name, authentication, driver, network endpoint and database permissions.
MongoDB connection fails	Confirm the MongoDB server is running, URI is correct and access is permitted.
Activity delivery pending	Restore MongoDB connectivity, then use an activity menu action to retry the outbox.
Report R3 produces cur.description = None	Confirm 03_reports.sql contains exactly the two views plus three SELECT batches and no extra batch.
SQL baseline checks fail after demo	Compare against the original seed state. Run baseline checks on a fresh database when necessary.
Duplicate enrolment error on repeat demo	Previous changes persist. Choose a fresh demo database rather than deleting existing work.
11. Running the application
```powershell
python -m main.main_module
```
Enter your name for the activity log. Select a menu number, enter the requested values, and press Enter to return to the menu.
Option	Function
1	Manage Employees
2	Manage Roles
3	Manage Skills
4	Role Skill Requirements
5	Manage Employee Skills
6	Manage Courses
7	Map Courses to Skills
8	Analyse Employee Skill Gap
9	Enrol Employee in Course
10	Complete Course
11	Drop Course
12	View Enrolments
13	Skill Gap per Employee (R1)
14	Course Completion Rate (R2)
15	Most Required Skills (R3)
16	View Recent Activity
17	Search by Record ID
18	Search by UTC Date Range
19	Activity Operation Counts
0	Exit
Master-data functions (1, 2, 3, 6) have Add, Edit, Delete and List submenus. Mapping functions allow set level, remove link and list operations. Assessments can be recorded and listed. All mandatory functional requirements and reports are accessible via the console.
12. Exception handling and code quality
The base project exception is `SkillBridgeError`. All domain exceptions are handled by the main menu, allowing the user to continue after an invalid operation.
Exception	Trigger / purpose
CourseFullError	A full course leads to a saved waitlist request and friendly notice.
DuplicateEnrolmentError	Duplicate employee/course request.
SkillIncreaseError	Direct attempt to raise an existing assessment.
InvalidLevelError	Skill level outside the allowed integer range.
RecordNotFoundError	Referenced record is missing.
InvalidInputError	Invalid numbers, descriptions, email, menu selections or date input.
InvalidTransitionError	Unsupported enrolment status change.
ConflictError	Conflicting records, reference constraints or business conflicts.
DatabaseError	SQL Server or MongoDB access error.
Technical quality measures
Parameterized SQL queries bind user values using placeholders.
Dynamic table/column names come from a fixed catalog, not user-supplied SQL identifiers.
Context-managed SQL transactions perform commit or rollback and close statements and connections.
MongoDB connections are closed after use.
The service maintains reusable validation and data access code with Python snake_case naming.
SQL row-locking and transaction logic protect seat-limit decisions.
The outbox avoids losing successful activity events during temporary MongoDB unavailability.
The menu handles expected business and validation errors, including missing records and invalid dates. Unexpected programming faults still require correction and testing; no absolute crash-free claim is made.
Private configuration, virtual environments and generated caches are excluded from Git.
13. Testing and expected results
Use the project's virtual environment and run commands from the root directory.
```powershell
python -m main.entity_demo
python -m unittest discover -v
python -m tests.live_checks -v
python -m main.verify_database
```
Run the SQL baseline verification before making data-changing menu operations. Some checks intentionally compare original seed counts and statuses. Unit tests do not require a live database. The integration suite requires active SQL Server and MongoDB services and authorization to create/drop isolated randomly named `SkillBridgeTest_*` databases. Its test cleanup targets only those generated test databases, not SkillBridgeDB.
Test coverage and reference execution
The complete reference implementation was verified against Python 3.13, SQL Server 2022 and MongoDB 7.0 in a separate test environment.
Suite	Test count	Reference result
test_entities.py	16	16 passed
test_rules.py	13	13 passed
Python unit-test subtotal	29	29 passed
live_checks.py (database integration)	24	24 passed
Python tests total	53	53 passed
04_verify_database.sql (separate baseline checks)	25	25 passed
The original brief requires at least 15 passing unit tests. The reference includes 29 unit tests; it additionally includes 24 live integration tests and 25 SQL checks. The results above describe reference verification, not an independently verified run on the student's current computer. Execute each command locally, capture actual results, and update submission evidence if the local implementation differs.
Expected final lines for the Python suites:
```text
Ran 29 tests
OK
```
```text
Ran 24 tests
OK
```
Expected SQL baseline summary (untouched reference sample data):
```text
Totaltests  Passed  Failed  Passpercentage
25          25      0       100.00
```
Required test scenario traceability
Scenario	Required coverage from brief	Representative checks
TC01 (BR1)	Available seat vs. full course	test_capacity_notice; live test_01 and test_02.
TC02 (BR2)	Valid vs. duplicate enrolment	test_duplicate_refused; live test_03 and test_04.
TC03 (BR3)	Allowed vs. unauthorized skill increase	test_assessment_cannot_raise, test_course_improvement; live test_05 and test_07.
TC04 (BR4)	Valid and invalid skill levels	test_level_bounds, test_invalid_levels; live test_06.
TC05	Enrolment lifecycle and two or more gap examples	test_transitions; live test_07, test_08, test_09, test_10 and test_24.
TC06	R1, R2 and R3 produce correct results	live test_11, test_12 and test_13.
TC07	Unknown record raises not-found exception	live test_14.
TC08	Invalid/empty input rejected	test_empty_input, test_invalid_email, test_invalid_keyboard_number, test_invalid_keyboard_date, test_date_order.
Additional integration cases cover SQL rollback, MongoDB retry and aggregation, log queries, CRUD, protected references, capacity changes, new course mappings, empty reporting groups and removal of role requirements.
14. Ten-minute demonstration
The original brief requires both A1 and A2 demonstration scenarios. The sample IDs below refer to a fresh reference sample database. Complete each operation sequentially; return to the menu by pressing Enter.
A1 – Full course and duplicate enrolment
```text
Choice > 9
Employee ID > 1
Course ID > 2
Course full. Waitlisted successfully.
```
Repeat the same operation:
```text
Choice > 9
Employee ID > 1
Course ID > 2
Duplicate refused. This employee already requested this course.
```
SQL Masterclass has three occupied seats in the seed, so Arun Kumar's request goes to the waitlist.
A2 – Skill gap reduces after training
Before course completion:
```text
Choice > 8
Employee ID > 1
Target role ID > 1

Skill     Current  Required  Gap
Python          3         5    2
SQL             2         4    2
MongoDB         1         3    2

Gap score = 6
```
Arun already has an active enrolment in Advanced Python, course 1, in the original seed. Complete it:
```text
Choice > 10
Employee ID > 1
Course ID > 1

Completed enrolment 1.
Skill 1   3 -> 5
Skill 2   2 -> 4
```
Repeat the gap analysis (8, 1, 1):
```text
Skill     Current  Required  Gap
Python          5         5    0
SQL             4         4    0
MongoDB         1         3    2

Gap score = 2
```
The total positive gap falls from 6 to 2; the remaining MongoDB training need is visible. These are expected sample-data results, not a guarantee of the same values after the data has been changed.
Suggested presentation timing
Time	Demonstration
0–1 min	Introduce the business problem and project scope.
1–3 min	Show the layered architecture, ER diagram, SQL data and dual database connection.
3–5 min	Demonstrate A1: waitlist and duplicate refusal.
5–7 min	Demonstrate A2: skill gap, course completion and reduced gap.
7–8 min	Display R1–R3 reports and recent MongoDB activity, search and aggregation.
8–9 min	Demonstrate invalid menu input or missing record and show test evidence.
9–10 min	Explain deliverables, assumptions, learning outcomes and future scope.
Optional: drop employee 2 from course 2 after the A1 waitlist example to demonstrate the FIFO promotion of employee 1. Demonstrate menu 19 and show the documents in MongoDB Compass.
Demo changes persist. For a repeatable clean scenario, use a new dedicated database name in private configuration and initialize its fresh seed. Preserve existing work; never reset your main database just to match a sample screenshot.
15. Sprint plan and outcomes
The sprint titles and timeline below follow the original case-study document.
Sprint	Days	Official goal
Sprint 1	1–3	Database and Domain Model
Sprint 2	4–7	Data Access and Business Logic
Sprint 3	8–10	Application, Testing and Delivery
Sprint 1 — Database and Domain Model
Outcome	Evidence to include
S1-O1: Git repository and required layers	Repository link and project tree.
S1-O2: ER diagram of eight entities	ER diagram file and diagram in this README.
S1-O3: Tables, keys, constraints and sample data	01_tables.sql, 02_sample_data.sql and successful SQL execution evidence.
S1-O4: R1–R3 SQL queries	03_reports.sql and report output.
S1-O5: Entity classes and properties	entity/ code, entity demo and genuine sprint-1 tag.
Sprint 2 — Data Access and Business Logic
Outcome	Evidence to include
S2-O1: Settings and SQL Server/MongoDB connectivity	config.example.ini, property_reader.py, db_connection.py, successful connection output.
S2-O2: Abstract service contract	learning_service.py.
S2-O3: Custom exceptions	errors.py.
S2-O4: FR1–FR5, BR1–BR4 and parameterized SQL	learning_service_impl.py, rules.py, activity_dao.py and demonstrated operations.
S2-O5: Code review (naming, cleanup and reusable code)	Review notes, actual trainer feedback and genuine sprint-2 tag.
Sprint 3 — Application, Testing and Delivery
Outcome	Evidence to include
S3-O1: Loop-driven MainModule	main_module.py with all features and Exit.
S3-O2: Input validation and handled errors	console.py and invalid-input execution screenshot.
S3-O3: At least 15 passing unit tests	Unit test source and actual test report.
S3-O4: README with setup, scripts, tests and screenshots	This README and locally captured evidence.
S3-O5: Final submission and 10-minute demonstration	GitHub link or single ZIP, demo and genuine sprint-3 tag.
Sprint ceremonies
The brief specifies a 15-minute daily stand-up, a task board with To Do / In Progress / Done, a sprint review with the trainer and a 10-minute retrospective (one practice to keep and one improvement). Record real sprint activities and trainer feedback in `docs/sprint_review.md` or the actual task board. Do not invent dates, past meetings, feedback or historical Git commits.
16. Deliverables and evidence
The following checklist reproduces all 11 mandatory deliverables from the original brief. Mark each item complete only after the relevant artifact has been checked on the local project and, where applicable, reviewed by the trainer.
#	Deliverable	Sprint	Evidence / location
1	ER diagram and SQL scripts (tables, constraints and sample data)	1	docs/ER_diagram.*, sql/01_tables.sql, sql/02_sample_data.sql
2	Entity classes	1	entity/
3	Settings file, property reader and connection class, including MongoDB helper	2	config.example.ini, util/
4	Service interface and implementation with parameterized queries	2	dao/learning_service.py, dao/learning_service_impl.py
5	User-defined exceptions, thrown and handled	2	exception/errors.py, service code, main_module.py
6	MongoDB activity log with insert, find and aggregation demonstrated	2–3	dao/activity_dao.py, Compass captures, menu 16–19
7	Menu-driven console MainModule covering all functionalities	3	main/main_module.py
8	At least 15 passing unit tests	3	tests/ and local test results
9	README with setup and run instructions	3	README.md
10	Layered structure and track naming conventions	All	Python packages, snake_case methods and review notes
11	Single-file submission or GitHub link shared with trainer and Hexavarsity	3	Actual shared submission link or ZIP
Screenshot and evidence checklist
Capture the following from your own environment:
[ ] SQL Server database, tables and ER diagram.
[ ] Sample data and SQL baseline verification (before modifying the original test data).
[ ] SQL Server and MongoDB connection checks.
[ ] Console main menu and employee/course listing.
[ ] A1 waitlist and duplicate enrolment rejection.
[ ] A2 gap before completion, completion output and gap after completion.
[ ] R1, R2 and R3 report outputs.
[ ] MongoDB activity collection and sample stored documents.
[ ] MongoDB search by record ID and UTC date range.
[ ] MongoDB operation count aggregation.
[ ] Validation and exception handling example.
[ ] Passing unit and integration test summaries.
[ ] Git repository, sprint tags and final submission confirmation.
Save the captures under `docs/screenshots/`. For example, use the following filenames (create these artifacts before linking them in the README):
Suggested screenshot filename	Evidence
01_gap_before.png	Initial employee gap.
02_waitlist.png	Full course waitlisting.
03_duplicate.png	Duplicate request refused.
04_completion.png	Completion and skill improvements.
05_gap_after.png	Recalculated gap.
06_activity_counts.png	MongoDB operation counts.
07_connections.png	Both database connections.
08_mongodb_documents.png	Compass activity collection.
09_mongodb_filters.png	Record/date search.
10_reports.png	SQL reports (use separate captures if needed).
11_unit_tests.png	Passing unit tests.
12_integration_tests.png	Passing live tests.
13_sql_checks.png	SQL verification baseline.
14_invalid_input.png	Friendly exception handling.
To include a captured screenshot in the rendered README, add a Markdown image using its actual relative path, for example:
```markdown
![Skill-gap analysis before training](docs/screenshots/01_gap_before.png)
```
The reference project also contains example verification transcripts and screenshots generated in its test environment. Label those as reference evidence if included; do not present them as screenshots captured on your own computer. Reconstructed console visuals should be marked illustrative.
Save local text evidence
In the activated virtual environment:
```powershell
New-Item -ItemType Directory -Force evidence, docs\screenshots | Out-Null

python -m main.check_connections 2>&1 | Tee-Object -FilePath evidence\connections.txt
python -m main.verify_database 2>&1 | Tee-Object -FilePath evidence\sql_verification.txt
python -m unittest discover -v 2>&1 | Tee-Object -FilePath evidence\unit_tests.txt
python -m tests.live_checks -v 2>&1 | Tee-Object -FilePath evidence\live_tests.txt
```
Run the SQL verification on original sample data when recording the baseline. Review outputs before submission, and remove confidential information if any appears in a transcript. The remaining demo and screenshot evidence should be locally captured.
17. Version control and submission
The case study accepts either a single ZIP or a GitHub repository link shared with the trainer and Hexavarsity. A GitHub link is appropriate when maintaining sprint history.
From the project root:
```powershell
git status
git check-ignore config.ini .venv
git ls-files -- config.ini config.local.ini
```
If the project has not been initialized, use `git init`. Configure your Git identity if required.
Review the .gitignore and ensure private credentials are not tracked. The git ls-files check should produce no private configuration paths. If confidential settings were previously committed, remove them from tracking and rotate exposed credentials; ignoring a file does not remove it from earlier history.
Sprint tags
The original brief requires `sprint-1`, `sprint-2` and `sprint-3` at their respective milestones. Retain real commits and tags. Create each tag on its actual milestone commit, if supported by your history. Do not backdate or fabricate sprint history.
When the final code, tests and documents are reviewed:
```powershell
git add .
git status
git commit -m "Complete SkillBridge capstone"
git tag
```
Create the final tag only if it does not already exist and the final commit is the correct milestone:
```powershell
git tag -a sprint-3 -m "Sprint 3: Application, testing and delivery"
```
For a new GitHub repository, create an empty repository using your account and set its actual remote URL (replace the placeholder):
```powershell
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/SkillBridge.git
git push -u origin main
git push origin --tags
```
If origin already exists, inspect it with git remote -v and use the existing correct repository rather than adding another one.
Final submission: Share the real repository link with the trainer and Hexavarsity after confirming access. If submitting a ZIP instead, include source code, tests, SQL scripts, documentation, evidence and the configuration template; exclude the virtual environment and private connection settings.
18. Evaluation criteria
The original brief specifies the following marking rubric:
Criterion	Marks	Project evidence
Database design	15	ER diagram, 3NF, keys, constraints, seeds, views, transactions and MongoDB activity log.
Object-oriented design and layers	20	Encapsulated entity models, service abstraction, reusable layered structure.
Functionality	30	FR1–FR5, BR1–BR4, R1–R3, and A1/A2 demonstrations.
Exceptions and validation	10	Custom exception hierarchy, input validation, friendly handled errors.
Unit testing	15	Minimum 15 passing tests covering rules, calculation, lifecycle, reports and exceptions.
README and demo	10	Setup instructions, evidence and confident 10-minute demo.
Total	100	
Grade bands from the brief: Distinction (85+), Merit (70–84), Pass (50–69) and Re-submit (below 50). Actual marks are determined by the trainer; this README does not claim a grade.
19. Limitations and future enhancements
Current scope:
Console application designed for training, with locally configured databases.
Actor name logging rather than authentication and role-based permissions.
No web interface, REST API or external learning-system integration.
No verified enterprise load, uptime or performance benchmark.
SQL Server and MongoDB are separate systems; pending audit events may be delivered later when MongoDB is unavailable.
Potential future development:
Web or graphical interface.
Authentication and role-based access control.
Personalized training recommendations.
Learning progress notifications and dashboards.
REST API integration with HR or learning management systems.
Cloud deployment, automated CI checks and database-backed load testing.
Additional security hardening, monitoring and production-grade retry scheduling.
These are proposals, not features claimed to be implemented.
20. AI assistance and conclusion
AI assistance disclosure
OpenAI ChatGPT was used to assist with requirement analysis, architecture, SQL and Python source development, testing, debugging, documentation and demonstration preparation. The student is responsible for reviewing the implementation, understanding every component, verifying results on the local environment, recording actual evidence and explaining the code during evaluation.
Conclusion
SkillBridge demonstrates the practical application of Python programming, SQL schema design, object-oriented principles, service abstraction, business-rule validation, transactions, SQL Server connectivity, MongoDB activity logging and software testing in a workforce reskilling scenario.
The implementation maps the mandatory functional requirements, business rules, reports and demonstration scenarios to the three-sprint capstone plan. Final completion is supported by the submitted code, actual local verification evidence, documentation and repository or ZIP shared according to the training brief.
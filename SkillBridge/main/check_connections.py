from exception.errors import SkillBridgeError
from util.db_connection import DBConnection, MongoConnection
from util.property_reader import PropertyReader


def main():

    try:
        settings = PropertyReader()

    except SkillBridgeError as exc:
        print(exc)
        return 1

    errors = 0

    try:
        with DBConnection.transaction(settings) as cur:

            version, count = cur.execute(
                "SELECT CAST(SERVERPROPERTY('ProductVersion') "
                "AS VARCHAR(40)), COUNT(*) FROM dbo.enrolments"
            ).fetchone()

            print(
                f"SQL Server {version} OK | "
                f"{settings.database} | {count} enrolments"
            )

    except SkillBridgeError as exc:
        print(exc)
        errors += 1

    try:
        with MongoConnection.open(settings) as db:

            print(
                f"MongoDB OK | {db.name} | "
                f"{db.activity_log.count_documents({})} "
                "activity documents"
            )

    except SkillBridgeError as exc:
        print(exc)
        errors += 1

    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
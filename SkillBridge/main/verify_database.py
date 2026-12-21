from dao.learning_service_impl import results
from exception.errors import SkillBridgeError
from main.console import show_table
from util.db_connection import DBConnection
from util.property_reader import PropertyReader
from util.scripts import batches


def main():

    failed = 0

    try:
        with DBConnection.transaction(PropertyReader()) as cur:

            for q in batches("04_verify_database.sql"):

                cur.execute(q)

                while True:

                    if cur.description:

                        rows = results(cur)
                        show_table(rows)

                        if rows and "Failed" in rows[0]:
                            failed = rows[0]["Failed"]

                        print()

                    if not cur.nextset():
                        break

    except SkillBridgeError as exc:
        print(exc)
        return 1

    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
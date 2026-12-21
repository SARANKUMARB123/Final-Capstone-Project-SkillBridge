from exception.errors import SkillBridgeError
from util.property_reader import PropertyReader
from util.scripts import install


def main():

    try:
        settings = PropertyReader()
        fresh = install(settings)

        if fresh:
            print(
                f"Created {settings.database}: "
                "8 domain tables, 15 enrolments, "
                "2 report views and activity queue."
            )
        else:
            print(
                f"Prepared existing {settings.database}. "
                "Your current rows were preserved."
            )

    except SkillBridgeError as exc:
        print(exc)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
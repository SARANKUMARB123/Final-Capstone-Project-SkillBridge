import re
from datetime import date

from dao import rules
from exception.errors import InvalidInputError


def read_number(prompt):

    raw = input(prompt + " > ").strip()

    if not re.fullmatch(r"[0-9]{1,10}", raw):
        raise InvalidInputError(
            "Enter a positive whole number."
        )

    return rules.positive(int(raw))


def choose(prompt, options):

    answer = input(prompt + " > ").strip()

    if answer not in options:
        raise InvalidInputError(
            "Choose one of the listed options."
        )

    return answer


def read_date(prompt):

    raw = input(prompt + " (YYYY-MM-DD) > ").strip()

    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", raw):
            raise ValueError

        return date.fromisoformat(raw)

    except ValueError as exc:
        raise InvalidInputError(
            "Enter a valid date in YYYY-MM-DD format."
        ) from exc


def show_table(rows):

    if not rows:
        print("No matching records.")
        return

    names = list(rows[0])

    headers = [
        name.replace("_", " ").title().replace(" Id", " ID")
        for name in names
    ]

    values = [
        [
            "-" if row[n] is None else str(row[n])
            for n in names
        ]
        for row in rows
    ]

    widths = [
        max(len(header), *(len(v[i]) for v in values))
        for i, header in enumerate(headers)
    ]

    def show(row):
        print(
            "  ".join(
                value.ljust(width)
                for value, width in zip(row, widths)
            ).rstrip()
        )

    show(headers)
    show(["-" * width for width in widths])

    for row in values:
        show(row)
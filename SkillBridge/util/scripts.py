import re
from contextlib import closing

import pyodbc

from dao.catalog import TABLES
from exception.errors import ConflictError, DatabaseError
from util.db_connection import DBConnection
from util.property_reader import ROOT, PropertyReader


def batches(filename):

    text = (ROOT / "sql" / filename).read_text(
        encoding="utf-8-sig"
    )

    return [
        q.strip()
        for q in re.split(r"(?im)^\s*GO\s*$", text)
        if q.strip()
    ]


def create_database(settings):

    name = PropertyReader.check_name(settings.database)

    try:
        with closing(
            pyodbc.connect(
                settings.connection_string(master=True),
                timeout=6,
                autocommit=True
            )
        ) as conn, closing(conn.cursor()) as cur:

            if cur.execute(
                "SELECT DB_ID(?)", name
            ).fetchone()[0] is None:

                cur.execute(f"CREATE DATABASE [{name}]")

    except pyodbc.Error as exc:
        raise DatabaseError(
            "Cannot open master or create database. "
            "Check credentials or ask for an empty database."
        ) from exc


def execute_script(cur, filename, limit=None):

    for batch in batches(filename)[:limit]:
        cur.execute(batch)

        while cur.nextset():
            pass


def install(settings):

    create_database(settings)

    with DBConnection.transaction(settings) as cur:

        found = {
            row[0].lower()
            for row in cur.execute(
                "SELECT t.name FROM sys.tables t "
                "JOIN sys.schemas s ON s.schema_id=t.schema_id "
                "WHERE s.name='dbo' AND t.is_ms_shipped=0"
            ).fetchall()
        }

        expected = {
            t.name.lower() for t in TABLES.values()
        }

        fresh = not found

        if fresh:
            execute_script(cur, "01_tables.sql")
            execute_script(cur, "02_sample_data.sql")

        elif not expected <= found:
            raise ConflictError(
                "Database contains an incomplete or different "
                "schema. No rows changed. Check database name."
            )

        else:
            for t in TABLES.values():

                columns = {
                    r[0].lower()
                    for r in cur.execute(
                        "SELECT name FROM sys.columns "
                        "WHERE object_id=OBJECT_ID(?)",
                        "dbo." + t.name
                    ).fetchall()
                }

                if not set(t.fields) <= columns:
                    raise ConflictError(
                        f"Existing table {t.name} has different "
                        "columns. No rows changed."
                    )

        execute_script(cur, "03_reports.sql", 2)
        execute_script(cur, "05_activity_outbox.sql")

    return fresh
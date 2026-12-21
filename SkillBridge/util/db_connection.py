from contextlib import closing, contextmanager
from threading import RLock

import pyodbc
from pymongo import MongoClient
from pymongo.errors import PyMongoError

from exception.errors import ConflictError, DatabaseError


class DBConnection:

    connection = None
    lock = RLock()

    @staticmethod
    def get_connection(settings):

        if DBConnection.connection is None:
            DBConnection.connection = pyodbc.connect(
                settings.connection_string(),
                timeout=6,
                autocommit=False
            )
            DBConnection.connection.timeout = 15

        return DBConnection.connection

    @staticmethod
    @contextmanager
    def transaction(settings):

        with DBConnection.lock:
            try:
                conn = DBConnection.get_connection(settings)

                try:
                    with closing(conn.cursor()) as cursor:
                        yield cursor

                    conn.commit()

                except BaseException:
                    conn.rollback()
                    raise

            except pyodbc.IntegrityError as exc:
                raise ConflictError(
                    "Duplicate value or a record still in use. "
                    "Check linked rows first."
                ) from exc

            except pyodbc.Error as exc:
                raise DatabaseError(
                    "SQL Server operation failed. Check the "
                    "driver, settings, service and schema."
                ) from exc

            finally:
                conn, DBConnection.connection = (
                    DBConnection.connection, None
                )

                if conn is not None:
                    conn.close()


class MongoConnection:

    @staticmethod
    def get_database(settings):

        client = MongoClient(
            settings.mongo_uri,
            serverSelectionTimeoutMS=3500,
            connectTimeoutMS=3500,
            socketTimeoutMS=5000,
            tz_aware=True
        )

        try:
            client.admin.command("ping")
            return client[settings.mongo_name]

        except BaseException:
            client.close()
            raise

    @staticmethod
    @contextmanager
    def open(settings):

        try:
            database = MongoConnection.get_database(settings)

            try:
                yield database
            finally:
                database.client.close()

        except (PyMongoError, ValueError, OSError) as exc:
            raise DatabaseError(
                "MongoDB unavailable. Check its service, "
                "URI and permissions."
            ) from exc
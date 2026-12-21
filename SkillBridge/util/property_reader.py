import re
from configparser import ConfigParser, Error
from pathlib import Path

from exception.errors import DatabaseError

ROOT = Path(__file__).resolve().parents[1]


class PropertyReader:

    def __init__(self, folder=ROOT):
        self.config = ConfigParser(interpolation=None)

        try:
            self.config.read(
                [
                    folder / "config.example.ini",
                    folder / "config.ini",
                    folder / "config.local.ini"
                ],
                encoding="utf-8-sig"
            )

            s = self.config["sqlserver"]
            self.database = self.check_name(s["database"])

            self.mongo_name = self.check_name(
                self.config["mongodb"]["database"]
            )
            self.mongo_uri = self.config["mongodb"]["uri"]

            if not self.mongo_uri.startswith(
                ("mongodb://", "mongodb+srv://")
            ):
                raise ValueError

            self.connection_string()

        except (Error, ValueError, KeyError, OSError) as exc:
            raise DatabaseError(
                "Check both database sections in config.ini "
                "or config.local.ini."
            ) from exc

    @staticmethod
    def check_name(name):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,55}", name):
            raise DatabaseError(
                "Use a simple database name with letters, "
                "digits and underscores."
            )
        return name

    def connection_string(self, master=False):

        def quoted(value):
            return "{" + value.replace("}", "}}") + "}"

        s = self.config["sqlserver"]
        host, port = s["hostname"], s["port"]

        if not host or not s["driver"] or (
            port and not 1 <= int(port) <= 65535
        ):
            raise ValueError

        server = host + ("," + port if port else "")

        fields = {
            "DRIVER": s["driver"],
            "SERVER": server,
            "DATABASE": "master" if master else self.database,
            "Encrypt": "yes" if s.getboolean("encrypt") else "no",
            "TrustServerCertificate":
                "yes" if s.getboolean("trust_server_certificate")
                else "no"
        }

        if s.getboolean("trusted_connection"):
            fields["Trusted_Connection"] = "yes"
        else:
            if not s["username"] or not s["password"]:
                raise ValueError

            fields.update(
                UID=s["username"],
                PWD=s["password"]
            )

        return "".join(
            f"{key}={quoted(value)};"
            for key, value in fields.items()
        )
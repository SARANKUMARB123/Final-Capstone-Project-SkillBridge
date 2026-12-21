import json
from datetime import UTC, datetime, time

from dao.rules import positive, validate_dates
from exception.errors import InvalidInputError, SkillBridgeError
from util.db_connection import DBConnection, MongoConnection


class ActivityDAO:

    def __init__(self, settings):
        self.settings = settings

    @staticmethod
    def queue(cur, event):

        cur.execute(
            "INSERT INTO dbo.ActivityOutbox(event_id,payload) "
            "VALUES (?,?)",
            event["_id"],
            json.dumps(event, ensure_ascii=False)
        )

    def flush(self):

        with DBConnection.transaction(self.settings) as cur:

            pending = cur.execute(
                "SELECT event_id,payload FROM dbo.ActivityOutbox"
            ).fetchall()

            if not pending:
                return 0

            with MongoConnection.open(self.settings) as db:

                for event_id, payload in pending:

                    event = json.loads(payload)

                    event["timestamp"] = datetime.fromisoformat(
                        event["timestamp"]
                    )

                    db.activity_log.update_one(
                        {"_id": event_id},
                        {"$setOnInsert": event},
                        upsert=True
                    )

                    cur.execute(
                        "DELETE FROM dbo.ActivityOutbox "
                        "WHERE event_id=?",
                        event_id
                    )

        return len(pending)

    def try_flush(self):

        try:
            self.flush()

        except SkillBridgeError:
            return (
                "Activity delivery pending. SQL changes are saved. "
                "Use Activity log to retry."
            )

        return ""

    def find(self, record_id=None, start=None, end=None):

        query = {}

        if record_id is not None:
            query["record_id"] = positive(record_id)

        if start is not None or end is not None:

            if start is None or end is None:
                raise InvalidInputError("Supply both dates.")

            validate_dates(start, end)

            query["timestamp"] = {
                "$gte": datetime.combine(start, time.min, UTC),
                "$lte": datetime.combine(end, time.max, UTC)
            }

        with MongoConnection.open(self.settings) as db:

            cursor = db.activity_log.find(query).sort(
                "timestamp", -1
            )

            return list(cursor if query else cursor.limit(20))

    def counts(self):

        with MongoConnection.open(self.settings) as db:

            return list(
                db.activity_log.aggregate([
                    {
                        "$group": {
                            "_id": "$operation",
                            "count": {"$sum": 1}
                        }
                    },
                    {"$sort": {"_id": 1}}
                ])
            )
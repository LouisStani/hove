from datetime import UTC, datetime
from enum import Enum

from manager.db import cur


def insert_heath(service: str, state: Enum):
    value = [datetime.now(UTC), service, state]
    cur.execute(
        "INSERT INTO HEALTH (timestamp, service, state) VALUES (?, ?, ?)",
        value
    )
    cur.commit()


def insert_password(hash: str):
    value = [datetime.now(UTC), hash]
    cur.execute(
        "INSERT INTO PASSWORD (timestamp, hash) VALUES (?, ?)",
        value
    )
    cur.commit()

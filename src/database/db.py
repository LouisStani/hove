import os
import sys
from datetime import UTC, datetime
from enum import Enum

import mariadb


class database:
    def __init__(self) -> None:
        try:
            conn = mariadb.connect(
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_DATABASE")
            )
            self.cur = conn.cursor()
        except mariadb.Error as e:
            print(f"Error connecting to MariaDB Platform: {e}")
            sys.exit(1)

    ##
    ##  INSERT
    ##
    def insert_heath(self, service: str, state: Enum):
        value = [datetime.now(UTC), service, state]
        self.cur.execute(
            "INSERT INTO HEALTH (timestamp, service, state) VALUES (?, ?, ?)",
            value
        )
        self.cur.commit()

    def insert_password(self, hash: str):
        value = [datetime.now(UTC), hash]
        self.cur.execute(
            "INSERT INTO PASSWORD (timestamp, hash) VALUES (?, ?)",
            value
        )
        self.cur.commit()
    ##
    ##  SELECT
    ##


db = database()

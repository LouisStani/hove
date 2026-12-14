import os
import sys
from datetime import date
from enum import Enum

import mariadb

try:
    conn = mariadb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_DATABASE")
    )
except mariadb.Error as e:
    print(f"Error connecting to MariaDB Platform: {e}")
    sys.exit(1)

cur = conn.cursor()

def Insert(table: str, field: list[str], value: list[str | date | Enum]):
    fields = ""
    placeholder = ""
    for i, curr in enumerate(field):
        if i != 0:
            fields += ", "
        fields += curr
    for i, curr in enumerate(value):
        if i != 0:
            placeholder += ", "
        placeholder += "?"

    cur.execute(
        f"INSERT INTO {table}"
        f"({fields}) "
        f"VALUES ({placeholder})",
        value
    )
    conn.commit()

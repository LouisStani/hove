from datetime import UTC, datetime

from fastapi import FastAPI

from listener.db import Insert
from listener.types import Password

app = FastAPI()


@app.post("/password")
async def update(password: Password):
    Insert(
        "PASSWORD",
        ["timestamp", "hash"],
        [datetime.now(UTC).replace(tzinfo=None), Password.hash]
    )


from datetime import UTC, datetime

from fastapi import FastAPI

from listener.db import Insert
from listener.types import Password, Service

app = FastAPI()

@app.post("/health")
async def health(service: Service):
    Insert(
        "HEALTH",
        ["timestamp", "service", "state"],
        [datetime.now(UTC).replace(tzinfo=None), Service.name, Service.state]
    )


@app.post("/password")
async def update(password: Password):
    Insert(
        "PASSWORD",
        ["timestamp", "hash"],
        [datetime.now(UTC).replace(tzinfo=None), Password.hash]
    )


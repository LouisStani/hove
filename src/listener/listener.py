from datetime import UTC, datetime

from fastapi import FastAPI

from listener.types import Password, Service
from manager.db import insert_heath, insert_password

app = FastAPI()

@app.post("/health")
async def health(service: Service):
    insert_heath(
        "HEALTH",
        ["timestamp", "service", "state"],
        [datetime.now(UTC).replace(tzinfo=None), Service.name, Service.state]
    )


@app.post("/password")
async def update(password: Password):
    insert_password(
        "PASSWORD",
        ["timestamp", "hash"],
        [datetime.now(UTC).replace(tzinfo=None), Password.hash]
    )


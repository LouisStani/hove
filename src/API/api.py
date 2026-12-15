from fastapi import FastAPI

from API.types import Password, Service
from database.db import db

app = FastAPI()

@app.post("/health")
async def health(service: Service):
    db.insert_heath(Service.name, Service.state)


@app.post("/password")
async def update(password: Password):
    db.insert_password(Password.hash)


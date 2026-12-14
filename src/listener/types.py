from datetime import date

from pydantic import BaseModel


class Password(BaseModel):
    date: date
    hash: str

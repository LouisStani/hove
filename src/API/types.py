from enum import Enum

from pydantic import BaseModel


class State(Enum):
    DOWN = 0
    UP = 1

class Service(BaseModel):
    name: str
    state: State

class Password(BaseModel):
    hash: str

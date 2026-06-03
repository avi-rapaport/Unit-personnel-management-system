from pydantic import BaseModel
from fastapi import HTTPException
from enum import Enum
from logger_config import logger


class SoldierRank(str, Enum):
    PRIVATE = "private"
    SERGANT = "sergant"
    CAPTAIN = "captain"


class ValidSoldier(BaseModel):
    id: int
    full_name: str
    rank: SoldierRank
    status: str


def find_soldier_by_id(soldiers: list, id: int):
    for soldier in soldiers:
        if soldier.get("id") == id:
            return soldier
    return None

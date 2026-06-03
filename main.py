from logger_config import logger
from utils.io import load_from_json, save_to_json
from fastapi import FastAPI, HTTPException, status, Request
from utils.helper import ValidSoldier, find_soldier_by_id
from fastapi.responses import JSONResponse
import json

app = FastAPI()


@app.exception_handler(json.decoder.JSONDecodeError)
def except_json_error(req: Request, e: json.decoder.JSONDecodeError):
    logger.warning(f"Failed to decode JSON from client.")
    return JSONResponse(status_code=500, content={"message": "server internal error"})


@app.get("/soldiers")
def get_all_soldiers():
    logger.info("login for get all soldiers")
    soldiers = load_from_json()
    return soldiers


@app.get("/soldiers/{soldier_id}")
def get_soldier_by_id(soldier_id: int):
    logger.info(f"login for get soldier, id: {soldier_id}")
    soldiers = load_from_json()
    soldier = find_soldier_by_id(soldiers, soldier_id)
    if soldier is None:
        logger.warning("soldier not found!")
        raise HTTPException(status_code=404, detail="Soldier not found")
    return soldier


@app.post("/soldiers", status_code=status.HTTP_201_CREATED)
def add_new_soldier(new_soldier: ValidSoldier):
    logger.info(f"login for add new soldier, id: {new_soldier.id}")
    soldiers = load_from_json()
    soldier = new_soldier.__dict__
    if find_soldier_by_id(soldiers, soldier["id"]):
        logger.warning(f"soldier with{soldier["id"]} already exist!")
        raise HTTPException(
            status_code=400, detail=f"soldier with{soldier["id"]} already exist!"
        )
    soldiers.append(soldier)
    save_to_json(soldiers)
    return {"message": "soldier added successfully!"}


@app.put("/soldiers/{soldier_id}")
def update_soldier_info(soldier_id: int, updated_info: ValidSoldier):
    logger.info(f"login for update soldier info, id: {soldier_id}")
    soldiers = load_from_json()
    soldier = find_soldier_by_id(soldiers, soldier_id)
    if soldier is None:
        logger.warning("soldier not found!")
        raise HTTPException(status_code=404, detail="Soldier not found")
    updated_soldier = updated_info.__dict__
    soldier.update(updated_soldier)
    save_to_json(soldiers)
    return {"message": "soldier info updated successfully!"}


@app.delete("/soldiers/{soldier_id}")
def delete_soldier(soldier_id: int):
    logger.info(f"login for delete soldier, id: {soldier_id}")
    soldiers = load_from_json()
    soldier = find_soldier_by_id(soldiers, soldier_id)
    if soldier is None:
        logger.warning("soldier not found!")
        raise HTTPException(status_code=404, detail="Soldier not found")
    soldiers.remove(soldier)
    save_to_json(soldiers)
    return {"message": "soldier deleted successfully!"}

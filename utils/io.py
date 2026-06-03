import json
import os
from logger_config import logger

DATA_FILE = "soldiers.json"

if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
    with open(DATA_FILE, "w") as file:
        file.write("[]")


def load_from_json():
    with open(DATA_FILE, "r") as file:
        soldiers = json.load(file)
        if len(soldiers) == 0:
            logger.warning("soldier list is empty!")
        else:
            logger.info("soldier list loaded from file seccessfuly!")
        return soldiers


def save_to_json(updated_data):
    with open(DATA_FILE, "w") as file:
        json.dump(updated_data, file, indent=2)
        logger.info("soldier list saved to file seccessfuly!")

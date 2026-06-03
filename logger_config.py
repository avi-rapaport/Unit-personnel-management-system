import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s |  %(funcName)s | %(message)s | %(lineno)s",
    handlers=[logging.FileHandler("system.log"), logging.StreamHandler()],
)

logger = logging.getLogger(__name__)

import logging
from functools import wraps
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parents[2] / "logs" / "petshelter.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("petshelter")
logger.setLevel(logging.INFO)

if not any(
    isinstance(handler, logging.FileHandler)
    and Path(handler.baseFilename) == LOG_FILE
    for handler in logger.handlers
):
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    )
    logger.addHandler(file_handler)


def log_operation(func):
    """Log successful and failed calls to shelter operations."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            logger.info("%s completed successfully", func.__name__)
            return result
        except Exception as error:
            logger.exception("%s failed: %s", func.__name__, error)
            raise
    return wrapper

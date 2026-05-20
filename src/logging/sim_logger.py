import logging
from pathlib import Path


def configure_logging():

    # -------------------------------------------------
    # CREATE LOG DIRECTORY
    # -------------------------------------------------

    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    log_path = log_dir / "simulation.log"

    # -------------------------------------------------
    # CONFIGURE LOGGER
    # -------------------------------------------------

    logger = logging.getLogger("warehouse_sim")

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    logger.handlers.clear()

    # -------------------------------------------------
    # FILE HANDLER
    # -------------------------------------------------

    file_handler = logging.FileHandler(log_path)

    formatter = logging.Formatter(
        (
            "%(asctime)s | "
            "%(levelname)s | "
            "%(message)s"
        )
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    # -------------------------------------------------
    # OPTIONAL CONSOLE OUTPUT
    # -------------------------------------------------

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    return logger
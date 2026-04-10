# app/logger_config.py

"""
This file sets up logging for the project.

Logging helps us record what the program is doing.
This is important for debugging and monitoring.
"""

import logging
import os


def setup_logger() -> logging.Logger:
    """
    Create and return a logger object.

    The logger will print messages to the terminal,
    such as INFO, WARNING, or ERROR.
    """
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logger = logging.getLogger("agent_health_checker")
    return logger
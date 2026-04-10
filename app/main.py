# app/main.py

"""
This is the main entry point of the project.

What this script does:
1. Load test data from a JSON file
2. Run the health checker on each output
3. Log the results to the terminal
"""

import json
from pathlib import Path

from app.checker import evaluate_output
from app.logger_config import setup_logger


def load_json_data(file_path: str) -> list:
    """
    Load a JSON file and return its contents.

    Parameters:
        file_path (str): Path to the JSON file

    Returns:
        list: The loaded JSON data
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def main() -> None:
    """
    Main function of the program.
    """
    logger = setup_logger()

    data_path = Path("data/sample_outputs.json")
    records = load_json_data(str(data_path))

    logger.info("Starting agent health check...")
    logger.info("Loaded %d records", len(records))

    for record in records:
        result = evaluate_output(record["output"])

        logger.info(
            "Record ID=%s | Status=%s | Reason=%s",
            record["id"],
            result["status"],
            result["reason"]
        )

    logger.info("Health check finished.")


if __name__ == "__main__":
    main()
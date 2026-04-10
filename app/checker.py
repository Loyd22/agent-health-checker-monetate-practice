# app/checker.py

"""
This file contains the core logic for checking AI outputs.

We use simple rules to decide whether an output is healthy or not.
This is similar to a very small QA validation step.
"""

import os
from dotenv import load_dotenv

# Load values from the .env file
load_dotenv()

# Read the minimum allowed output length from .env
MIN_OUTPUT_LENGTH = int(os.getenv("MIN_OUTPUT_LENGTH", "10"))

# A small list of phrases we do not want in the output
BANNED_PHRASES = [
    "i don't know",
    "no idea",
    "cannot answer"
]


def evaluate_output(output_text: str) -> dict:
    """
    Check one output and return a result dictionary.

    Parameters:
        output_text (str): The AI-generated output text.

    Returns:
        dict: A dictionary containing:
            - status: PASS or FAIL
            - reason: explanation of why it passed or failed
    """

    # Rule 1: output should not be empty
    if not output_text or not output_text.strip():
        return {
            "status": "FAIL",
            "reason": "Output is empty"
        }

    # Rule 2: output should be long enough
    if len(output_text.strip()) < MIN_OUTPUT_LENGTH:
        return {
            "status": "FAIL",
            "reason": f"Output is too short. Minimum length is {MIN_OUTPUT_LENGTH}"
        }

    # Rule 3: output should not contain banned phrases
    lower_text = output_text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lower_text:
            return {
                "status": "FAIL",
                "reason": f"Output contains banned phrase: '{phrase}'"
            }

    # If all rules pass, mark it as PASS
    return {
        "status": "PASS",
        "reason": "Output looks healthy"
    }
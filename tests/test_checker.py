# tests/test_checker.py

"""
This file contains automated tests for the output checker.

Each test checks one expected behavior.
"""

from app.checker import evaluate_output


def test_empty_output_should_fail():
    """
    Empty text should fail.
    """
    result = evaluate_output("")
    assert result["status"] == "FAIL"
    assert result["reason"] == "Output is empty"


def test_short_output_should_fail():
    """
    Very short text should fail.
    """
    result = evaluate_output("Okay")
    assert result["status"] == "FAIL"
    assert "too short" in result["reason"]


def test_banned_phrase_should_fail():
    """
    Output with a banned phrase should fail.
    """
    result = evaluate_output("I don't know the answer.")
    assert result["status"] == "FAIL"
    assert "banned phrase" in result["reason"]


def test_valid_output_should_pass():
    """
    A normal useful output should pass.
    """
    result = evaluate_output("This product is recommended based on your preferences.")
    assert result["status"] == "PASS"
    assert result["reason"] == "Output looks healthy"


def test_whitespace_output_should_fail():
    """
    Output with only spaces should fail.
    """
    result = evaluate_output("   ")
    assert result["status"] == "FAIL"
    assert result["reason"] == "Output is empty"
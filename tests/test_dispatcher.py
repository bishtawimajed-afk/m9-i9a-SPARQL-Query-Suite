import sys
import subprocess
import pytest

def test_valid_intent_select():
    result = subprocess.run(
        [sys.executable, "query.py", "list authors at NeurIPS"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert ":author" in result.stdout

def test_valid_intent_ask():
    result = subprocess.run(
        [sys.executable, "query.py", "has prolific author"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0
    assert "True" in result.stdout or "False" in result.stdout

def test_invalid_intent_error_handling():
    result = subprocess.run(
        [sys.executable, "query.py", "invalid intent look up"],
        capture_output=True,
        text=True
    )
    assert result.returncode != 0
    assert "Error: Unknown intent" in result.stderr
    assert "Supported intents are:" in result.stderr
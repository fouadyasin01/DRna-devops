import subprocess
import json
import pytest
import sys
import os


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from verify_env import check_tools, TOOLS

def test_tools_dict_structure():
    for key, value in TOOLS.items():
        assert isinstance(value, list)

def test_subprocess_found(monkeypatch):
    class MockResult:
        returncode = 0
        stdout = "Docker version 20.10.7"

    def fake_run(*a, **kw):
        return MockResult()

    monkeypatch.setattr(subprocess, "run", fake_run)
    output = check_tools(verbose=True)
    assert "FOUND" in output

def test_subprocess_missing(monkeypatch):
    def fake_run(*a, **kw):
        raise FileNotFoundError()

    monkeypatch.setattr(subprocess, "run", fake_run)
    output = check_tools(verbose=False)
    assert "MISSING" in output

def test_json_output(monkeypatch):
    class MockResult:
        returncode = 0
        stdout = "Git version 2.30.0"

    def fake_run(*a, **kw):
        return MockResult()

    monkeypatch.setattr(subprocess, "run", fake_run)
    output = check_tools(json_output=True)
    data = json.loads(output)
    print(data)
    assert all(status == "FOUND" for status in data.values())


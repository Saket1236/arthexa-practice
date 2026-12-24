import sys
from pathlib import Path


# Find the project root directory

project_root = Path(__file__).resolve().parents[2]


# Locate the updated Bill Splitter from Day 2 Task5

task5_folder = project_root / "Day 2" / "Task5"


# Add Task5 folder to Python's module search path

sys.path.insert(0, str(task5_folder))


# Import functions from bill_splitter.py

from bill_splitter import total_with_tip
from bill_splitter import share_per_person
from bill_splitter import main


# Test 1 - Normal bill calculation

def test_normal_bill():

    assert total_with_tip(1200, 10) == 1320


# Test 2 - Zero tip

def test_zero_tip():

    assert total_with_tip(1000, 0) == 1000


# Test 3 - Equal bill distribution

def test_equal_share():

    assert share_per_person(1320, 4) == 330


# Test 4 - One person

def test_one_person():

    assert share_per_person(1000, 1) == 1000


# Test 5 - Zero people

def test_zero_people(monkeypatch, capsys):

    inputs = iter(["1200", "10", "0"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "People must be at least 1" in output


# Test 6 - Negative bill amount

def test_negative_bill(monkeypatch, capsys):

    inputs = iter(["-500", "10", "2"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "greater than zero" in output


# Test 7 - Invalid tip percentage

def test_invalid_tip(monkeypatch, capsys):

    inputs = iter(["1000", "500", "4"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "Tip must be between 0 and 100" in output


# Test 8 - Invalid text input

def test_invalid_input(monkeypatch, capsys):

    inputs = iter(["abc", "10", "4"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    output = capsys.readouterr().out

    assert "Enter a valid number" in output
########################################################
# Student Record Validation Tests
########################################################

import pytest

from student_pipeline import normalize_record
from student_pipeline import generate_summary


@pytest.mark.parametrize("name, marks, expected", [

    ("Samarth", "85", 85),
    (" Rahul ", "0", 0),
    ("Amit", "100", 100)

])
def test_valid_records(name, marks, expected):

    record = normalize_record({
        "name": name,
        "marks": marks
    })

    assert record["name"] == name.strip()

    assert record["marks"] == expected


@pytest.mark.parametrize("record", [

    {"name": "", "marks": "50"},
    {"name": None, "marks": "50"},
    {"name": "Samarth", "marks": "-1"},
    {"name": "Samarth", "marks": "101"},
    {"name": "Samarth", "marks": "abc"},
    {"name": "Samarth", "marks": None}

])
def test_invalid_records(record):

    with pytest.raises(ValueError):

        normalize_record(record)


def test_summary():

    records = [
        {"name": "Samarth", "marks": 80},
        {"name": "Rahul", "marks": 30},
        {"name": "Amit", "marks": 100}
    ]

    report = generate_summary(records, 4)

    assert report["average_marks"] == 70.0

    assert report["passed_students"] == 2

    assert report["failed_students"] == 1

    assert report["rejected_records"] == 4
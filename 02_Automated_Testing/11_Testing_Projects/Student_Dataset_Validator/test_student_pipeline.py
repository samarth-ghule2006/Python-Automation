########################################################
# Student Dataset Integration Tests
########################################################

import json
import pytest

from student_pipeline import load_records
from student_pipeline import process_dataset


def test_load_records(sample_csv):

    records, rejected = load_records(sample_csv)

    assert len(records) == 3

    assert rejected == 4


def test_missing_file(tmp_path):

    with pytest.raises(FileNotFoundError):

        load_records(tmp_path / "missing.csv")


def test_missing_header(tmp_path):

    file_path = tmp_path / "invalid.csv"

    file_path.write_text(
        "name,age\nSamarth,20",
        encoding="utf-8"
    )

    with pytest.raises(
        ValueError,
        match="Required columns are missing"
    ):

        load_records(file_path)


def test_complete_pipeline(sample_csv, tmp_path):

    output_path = tmp_path / "report.json"

    report = process_dataset(sample_csv, output_path)

    expected = {
        "total_records": 7,
        "valid_records": 3,
        "rejected_records": 4,
        "average_marks": 70.0,
        "passed_students": 2,
        "failed_students": 1
    }

    assert report == expected

    assert output_path.exists()

    saved_report = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert saved_report == expected


def test_empty_dataset(tmp_path):

    input_path = tmp_path / "empty.csv"

    input_path.write_text(
        "name,marks\n",
        encoding="utf-8"
    )

    output_path = tmp_path / "report.json"

    report = process_dataset(input_path, output_path)

    assert report["valid_records"] == 0

    assert report["average_marks"] is None

    assert report["passed_students"] == 0

    assert report["failed_students"] == 0
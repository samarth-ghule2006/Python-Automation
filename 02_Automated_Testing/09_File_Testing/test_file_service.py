########################################################
# Testing File Handling Functions
########################################################

import pytest

from file_service import WriteText
from file_service import ReadText
from file_service import CountLines


def test_write_text(tmp_path):

    FilePath = tmp_path / "notes.txt"

    WriteText(FilePath, "Python Programming")

    assert FilePath.exists()

    assert FilePath.read_text(
        encoding="utf-8"
    ) == "Python Programming"


def test_read_text(tmp_path):

    FilePath = tmp_path / "notes.txt"

    FilePath.write_text("Data Science", encoding="utf-8")

    assert ReadText(FilePath) == "Data Science"


def test_count_lines(tmp_path):

    FilePath = tmp_path / "notes.txt"

    FilePath.write_text(
        "Python\nMachine Learning\nData Science",
        encoding="utf-8"
    )

    assert CountLines(FilePath) == 3


def test_missing_file(tmp_path):

    FilePath = tmp_path / "missing.txt"

    with pytest.raises(FileNotFoundError):

        ReadText(FilePath)
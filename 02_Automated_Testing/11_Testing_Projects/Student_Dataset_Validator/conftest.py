########################################################
# Shared Testing Fixtures
########################################################

import pytest


@pytest.fixture
def sample_csv(tmp_path):

    file_path = tmp_path / "students.csv"

    file_path.write_text(
        "name,marks\n"
        "Samarth,80\n"
        "Rahul,30\n"
        "Amit,100\n"
        ",50\n"
        "Riya,101\n"
        "Kunal,abc\n"
        "Neha,\n",
        encoding="utf-8"
    )

    return file_path
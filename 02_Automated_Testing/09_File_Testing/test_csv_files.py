########################################################
# CSV File Testing
########################################################

from file_service import LoadRecords


def test_csv_records(tmp_path):

    FilePath = tmp_path / "students.csv"

    FilePath.write_text(
        "Name,Marks\nSamarth,85\nRahul,90\nAmit,75",
        encoding="utf-8"
    )

    Records = LoadRecords(FilePath)

    assert len(Records) == 3

    assert Records[0]["Name"] == "Samarth"

    assert Records[0]["Marks"] == "85"


def test_header_only_csv(tmp_path):

    FilePath = tmp_path / "students.csv"

    FilePath.write_text(
        "Name,Marks\n",
        encoding="utf-8"
    )

    Records = LoadRecords(FilePath)

    assert Records == []
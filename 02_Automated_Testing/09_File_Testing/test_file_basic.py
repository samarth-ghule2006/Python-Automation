########################################################
# Basic File Testing Using Pytest
########################################################

def test_file_creation(tmp_path):

    FilePath = tmp_path / "demo.txt"

    FilePath.write_text("Hello Python", encoding="utf-8")

    assert FilePath.exists()


def test_file_content(tmp_path):

    FilePath = tmp_path / "demo.txt"

    FilePath.write_text("Hello Python", encoding="utf-8")

    Data = FilePath.read_text(encoding="utf-8")

    assert Data == "Hello Python"


def test_file_deletion(tmp_path):

    FilePath = tmp_path / "demo.txt"

    FilePath.write_text("Hello Python", encoding="utf-8")

    FilePath.unlink()

    assert not FilePath.exists()
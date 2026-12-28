########################################################
# Mocking Student Report Generation
########################################################

import pytest

from unittest.mock import patch

from student_pipeline import process_dataset


def test_mock_report_writing(sample_csv, tmp_path):

    output_path = tmp_path / "report.json"

    with patch("student_pipeline.write_report") as mock_writer:

        report = process_dataset(sample_csv, output_path)

        mock_writer.assert_called_once_with(
            report,
            output_path
        )

        assert report["valid_records"] == 3

        assert not output_path.exists()


def test_report_write_failure(sample_csv, tmp_path):

    output_path = tmp_path / "report.json"

    with patch(
        "student_pipeline.write_report",
        side_effect=OSError("Simulated disk error")
    ):

        with pytest.raises(
            OSError,
            match="Simulated disk error"
        ):

            process_dataset(sample_csv, output_path)
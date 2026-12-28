########################################################
# Student Dataset Validator CLI
########################################################

import argparse
import json

from pathlib import Path

from student_pipeline import process_dataset


def main():

    parser = argparse.ArgumentParser(
        description="Student Dataset Validator"
    )

    parser.add_argument("input_file", type=Path)

    parser.add_argument("output_file", type=Path)

    args = parser.parse_args()

    report = process_dataset(
        args.input_file,
        args.output_file
    )

    print(json.dumps(report, indent=4))


if __name__ == "__main__":

    main()
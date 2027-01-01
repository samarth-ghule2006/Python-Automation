import schedule
import subprocess
import sys
import time

from pathlib import Path


def execute_pipeline():

    worker = Path(__file__).resolve().with_name("worker.py")

    tasks = [
        "Data Collection",
        "Data Validation",
        "Report Generation"
    ]

    print("\nPipeline Started", flush=True)

    try:

        for task in tasks:

            subprocess.run(
                [sys.executable, str(worker), task, "2"],
                check=True,
                timeout=15
            )

        print("Pipeline Completed Successfully")

    except subprocess.CalledProcessError:

        print("Pipeline Failed")

    except subprocess.TimeoutExpired:

        print("Pipeline Task Timed Out")


def main():

    schedule.every(10).seconds.do(execute_pipeline)

    print("Pipeline Scheduler Started")

    try:

        while True:

            schedule.run_pending()

            time.sleep(0.5)

    except KeyboardInterrupt:

        print("\nScheduler Stopped")


if __name__ == "__main__":
    main()
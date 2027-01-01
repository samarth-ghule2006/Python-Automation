import schedule
import subprocess
import sys
import time

from pathlib import Path
from datetime import datetime


def execute_process():

    worker = Path(__file__).resolve().with_name("worker.py")

    print("\nScheduled Execution :", datetime.now(), flush=True)

    try:

        subprocess.run(
            [sys.executable, str(worker), "Scheduled Task", "2"],
            check=True,
            timeout=15
        )

        print("Execution Successful")

    except subprocess.CalledProcessError:

        print("Process Execution Failed")

    except subprocess.TimeoutExpired:

        print("Process Execution Timed Out")


def main():

    schedule.every(5).seconds.do(execute_process)

    print("Scheduler Started")

    print("Press Ctrl+C to stop")

    try:

        while True:

            schedule.run_pending()

            time.sleep(0.5)

    except KeyboardInterrupt:

        print("\nScheduler Stopped")


if __name__ == "__main__":
    main()
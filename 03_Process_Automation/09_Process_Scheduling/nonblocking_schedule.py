import schedule
import subprocess
import sys
import time

from pathlib import Path


def main():

    worker = Path(__file__).resolve().with_name("worker.py")

    process = None

    def execute_process():

        nonlocal process

        # Do not start another instance if one is running.

        if process is not None and process.poll() is None:

            print("Previous Process Still Running - Skipping")

            return

        process = subprocess.Popen(
            [sys.executable, str(worker), "Long Task", "8"]
        )

        print("New Process Started :", process.pid, flush=True)

    schedule.every(3).seconds.do(execute_process)

    print("Non-blocking Scheduler Started")

    try:

        while True:

            schedule.run_pending()

            if process is not None:

                exit_code = process.poll()

                if exit_code is not None:

                    print("Process Finished | Exit Code :", exit_code)

                    process = None

            time.sleep(0.5)

    except KeyboardInterrupt:

        print("\nScheduler Stopped")

    finally:

        if process is not None and process.poll() is None:

            process.terminate()

            try:

                process.wait(timeout=3)

            except subprocess.TimeoutExpired:

                process.kill()

                process.wait()


if __name__ == "__main__":
    main()
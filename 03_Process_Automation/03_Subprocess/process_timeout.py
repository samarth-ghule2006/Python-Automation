import subprocess
import sys

def main():

    try:

        print("Starting process...")

        subprocess.run(
            [sys.executable, "-c", "import time; time.sleep(10)"],
            timeout=3
        )

        print("Process completed")

    except subprocess.TimeoutExpired:

        print("Process exceeded the time limit")

        print("Process terminated")


if __name__ == "__main__":
    main()
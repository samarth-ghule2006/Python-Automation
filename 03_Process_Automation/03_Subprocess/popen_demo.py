import subprocess
import sys

def main():

    process = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(5)"]
    )

    print("Child process started")

    print("Child PID :", process.pid)

    print("Parent process continues execution")

    print("Process Status :", process.poll())

    print("Waiting for child process...")

    process.wait()

    print("Child process completed")

    print("Return Code :", process.returncode)


if __name__ == "__main__":
    main()
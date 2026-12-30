import subprocess
import sys
import time

def main():

    process = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(60)"]
    )

    try:

        print("Process Started")

        print("PID :", process.pid)

        time.sleep(3)

    finally:

        if process.poll() is None:

            print("Requesting Termination")

            process.terminate()

            try:

                process.wait(timeout=3)

                print("Process Terminated Normally")

            except subprocess.TimeoutExpired:

                print("Process Did Not Stop")

                print("Forcefully Terminating Process")

                process.kill()

                process.wait()

    print("Return Code :", process.returncode)

if __name__ == "__main__":
    main()
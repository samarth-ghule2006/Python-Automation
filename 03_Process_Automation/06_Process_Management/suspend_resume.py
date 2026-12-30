import subprocess
import psutil
import sys
import time

def main():

    child_code = """
import time

for i in range(1, 11):

    print("Iteration :", i, flush=True)

    time.sleep(1)
"""

    child = subprocess.Popen(
        [sys.executable, "-c", child_code]
    )

    try:

        process = psutil.Process(child.pid)

        print("Child PID :", child.pid, flush=True)

        time.sleep(3)

        print("\nSuspending Process", flush=True)

        process.suspend()

        time.sleep(5)

        print("\nResuming Process", flush=True)

        process.resume()

        child.wait()

        print("\nProcess Completed")

    finally:

        if child.poll() is None:

            child.kill()

            child.wait()

if __name__ == "__main__":
    main()
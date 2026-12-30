import subprocess
import sys
import time

def main():

    max_attempts = 3

    child_code = """
import sys

attempt = int(sys.argv[1])

if attempt < 3:

    print("Task Failed")

    sys.exit(1)

print("Task Successful")

sys.exit(0)
"""

    for attempt in range(1, max_attempts + 1):

        print(f"\nAttempt : {attempt}", flush=True)

        result = subprocess.run(
            [sys.executable, "-c", child_code, str(attempt)]
        )

        if result.returncode == 0:

            print("Process Completed Successfully")

            break

        print("Process Failed")

        if attempt < max_attempts:

            print("Retrying after 2 seconds")

            time.sleep(2)

    else:

        print("Maximum Attempts Reached")

if __name__ == "__main__":
    main()
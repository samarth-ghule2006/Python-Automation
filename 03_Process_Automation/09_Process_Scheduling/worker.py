import os
import sys
import time


def main():

    task = sys.argv[1] if len(sys.argv) > 1 else "Demo Task"

    duration = int(sys.argv[2]) if len(sys.argv) > 2 else 2

    print(f"{task} Started", flush=True)

    print("Process ID :", os.getpid(), flush=True)

    time.sleep(duration)

    print(f"{task} Completed", flush=True)


if __name__ == "__main__":
    main()
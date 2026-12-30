import psutil
from datetime import datetime

def main():

    process = psutil.Process()

    print("Process ID :", process.pid)

    print("Process Name :", process.name())

    print("Parent Process ID :", process.ppid())

    print("Username :", process.username())

    print("Status :", process.status())

    print("Number of Threads :", process.num_threads())

    start_time = datetime.fromtimestamp(
        process.create_time()
    )

    print("Creation Time :", start_time)

    print("Is Running :", process.is_running())


if __name__ == "__main__":
    main()
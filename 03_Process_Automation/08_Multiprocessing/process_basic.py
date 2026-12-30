import multiprocessing
import os
import time


def task(name):

    print(f"{name} started | PID : {os.getpid()}")

    for i in range(1, 6):

        print(f"{name} : {i}")

        time.sleep(1)


def main():

    print("Parent PID :", os.getpid())

    process1 = multiprocessing.Process(
        target=task,
        args=("Process 1",)
    )

    process2 = multiprocessing.Process(
        target=task,
        args=("Process 2",)
    )

    process1.start()
    process2.start()

    process1.join()
    process2.join()

    print("All Processes Completed")

    print("Exit Code 1 :", process1.exitcode)
    print("Exit Code 2 :", process2.exitcode)


if __name__ == "__main__":
    main()
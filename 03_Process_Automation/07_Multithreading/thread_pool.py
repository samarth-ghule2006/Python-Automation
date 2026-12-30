from concurrent.futures import ThreadPoolExecutor
import threading
import time

def task(number):

    thread_name = threading.current_thread().name

    print(f"Task {number} started by {thread_name}")

    time.sleep(2)

    return f"Task {number} Completed"

def main():

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=3) as executor:

        results = list(executor.map(task, range(1, 7)))

    for result in results:

        print(result)

    end = time.perf_counter()

    print(f"Total Time : {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
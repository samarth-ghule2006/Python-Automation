from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import ProcessPoolExecutor
import time


def calculate(number):

    result = 0

    for i in range(number):

        result += i * i

    return result


def main():

    tasks = [3000000] * 4

    # Sequential Execution

    start = time.perf_counter()

    sequential_results = [
        calculate(number) for number in tasks
    ]

    sequential_time = time.perf_counter() - start

    # Multithreading

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:

        thread_results = list(
            executor.map(calculate, tasks)
        )

    thread_time = time.perf_counter() - start

    # Multiprocessing

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:

        process_results = list(
            executor.map(calculate, tasks)
        )

    process_time = time.perf_counter() - start

    # Verify all implementations produce the same results

    assert sequential_results == thread_results
    assert sequential_results == process_results

    print(f"Sequential Time : {sequential_time:.4f} seconds")

    print(f"Multithreading Time : {thread_time:.4f} seconds")

    print(f"Multiprocessing Time : {process_time:.4f} seconds")

    print("All Results Verified Successfully")


if __name__ == "__main__":
    main()
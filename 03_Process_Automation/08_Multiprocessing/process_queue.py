import multiprocessing
from queue import Empty


def calculate(queue):

    result = 10 + 20

    queue.put(result)


def main():

    queue = multiprocessing.Queue()

    process = multiprocessing.Process(
        target=calculate,
        args=(queue,)
    )

    process.start()

    try:

        result = queue.get(timeout=5)

        print("Result Received :", result)

    except Empty:

        print("No result received within the timeout")

    finally:

        process.join(timeout=5)

        if process.is_alive():

            process.terminate()
            process.join()

        queue.close()


if __name__ == "__main__":
    main()
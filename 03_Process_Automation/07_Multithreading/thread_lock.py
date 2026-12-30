import threading

counter = 0

lock = threading.Lock()

def increment():

    global counter

    with lock:

        value = counter

        counter = value + 1

def main():

    thread1 = threading.Thread(target=increment)

    thread2 = threading.Thread(target=increment)

    thread1.start()

    thread2.start()

    thread1.join()

    thread2.join()

    print("Expected Counter : 2")

    print("Actual Counter :", counter)

if __name__ == "__main__":
    main()
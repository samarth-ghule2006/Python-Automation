import psutil

def main():

    processes = psutil.pids()

    print("Total Processes :", len(processes))

    print("\nProcess IDs :")

    for pid in processes:

        print(pid)


if __name__ == "__main__":
    main()
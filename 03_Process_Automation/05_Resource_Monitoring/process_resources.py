import psutil

def main():

    try:

        pid = int(input("Enter Process ID : "))

        if pid <= 0:

            print("Enter a positive PID")

            return

        process = psutil.Process(pid)

        print("Process Name :", process.name())

        print("CPU Usage :", process.cpu_percent(interval=1), "%")

        memory = process.memory_info()

        print(f"RSS : {memory.rss / (1024 ** 2):.2f} MiB")

        print(f"VMS : {memory.vms / (1024 ** 2):.2f} MiB")

        print(f"Memory Usage : {process.memory_percent():.2f}%")

        print("Threads :", process.num_threads())

    except ValueError:

        print("Enter a valid Process ID")

    except psutil.NoSuchProcess:

        print("Process does not exist")

    except psutil.AccessDenied:

        print("Permission denied")

if __name__ == "__main__":
    main()
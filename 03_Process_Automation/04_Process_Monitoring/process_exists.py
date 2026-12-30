import psutil

def main():

    try:

        pid = int(input("Enter Process ID : "))

        if pid <= 0:

            print("Enter a positive Process ID")

            return

        if psutil.pid_exists(pid):

            process = psutil.Process(pid)

            print("Process Found")

            print("Name :", process.name())

            print("Status :", process.status())

            print("Username :", process.username())

        else:

            print("Process does not exist")

    except ValueError:

        print("Enter a valid integer")

    except psutil.NoSuchProcess:

        print("Process no longer exists")

    except psutil.AccessDenied:

        print("Permission denied")


if __name__ == "__main__":
    main()
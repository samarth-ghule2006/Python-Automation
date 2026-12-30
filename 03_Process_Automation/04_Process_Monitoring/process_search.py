import psutil

def main():

    search_name = input(
        "Enter process name : "
    ).strip().lower()

    if not search_name:

        print("Please enter a valid process name")

        return

    count = 0

    for process in psutil.process_iter(
        ["pid", "name"]
    ):

        name = process.info["name"] or ""

        if search_name in name.lower():

            print("PID :", process.info["pid"])

            print("Name :", name)

            print("-" * 40)

            count += 1

    if count == 0:

        print("No matching process found")

    else:

        print("Total Matching Processes :", count)


if __name__ == "__main__":
    main()
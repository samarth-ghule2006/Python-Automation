import psutil

def main():

    print(f"{'PID':<10}{'NAME':<35}{'STATUS':<15}")

    print("-" * 60)

    for process in psutil.process_iter(
        ["pid", "name", "status"]
    ):

        info = process.info

        name = info["name"] or "Unknown"

        status = info["status"] or "Unknown"

        print(
            f"{info['pid']:<10}"
            f"{name:<35}"
            f"{status:<15}"
        )


if __name__ == "__main__":
    main()
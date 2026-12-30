import psutil

def main():

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_info"]
    ):

        info = process.info

        if info["memory_info"] is None:

            continue

        processes.append({

            "pid": info["pid"],

            "name": info["name"] or "Unknown",

            "memory": info["memory_info"].rss

        })

    processes.sort(
        key=lambda process: process["memory"],
        reverse=True
    )

    print(f"{'PID':<10}{'NAME':<35}{'RAM (MiB)':>12}")

    print("-" * 57)

    for process in processes[:10]:

        memory = process["memory"] / (1024 ** 2)

        print(
            f"{process['pid']:<10}"
            f"{process['name'][:34]:<35}"
            f"{memory:>12.2f}"
        )

if __name__ == "__main__":
    main()
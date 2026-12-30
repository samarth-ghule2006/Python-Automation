import os

def main():
    print("Current Directory:", flush=True)
    os.system("pwd")

    print("\nDirectory Contents:", flush=True)
    os.system("ls")

    print("\nCurrent User:", flush=True)
    os.system("whoami")

    print("\nSystem Date:", flush=True)
    os.system("date")


if __name__ == "__main__":
    main()
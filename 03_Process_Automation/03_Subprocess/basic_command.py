import subprocess

def main():
    print("Current Directory : ", flush=True)
    subprocess.run(["pwd"])
    
    print("\nDirectory Contents : ",flush=True)
    subprocess.run(["ls", "-l"])
    
    print("\nCurrent User : ",flush=True)
    subprocess.run(["whoami"])
    
if __name__ == "__main__":
    main()
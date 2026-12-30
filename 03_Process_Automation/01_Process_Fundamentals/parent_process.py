import os 

def main():
    print("Process ID : ",os.getpid())
    print("Parent Process ID : ",os.getppid())
    
if __name__ == "__main__":
    main()
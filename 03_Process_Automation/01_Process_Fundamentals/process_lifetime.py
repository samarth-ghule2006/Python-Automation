import os
import time

def main():
    print("Process started")
    print("Process ID : ",os.getpid())
    
    print("Waiting for 60 seconds...")
    
    time.sleep(60)
    
    print("Process completed")
    
if __name__ == "__main__":
    main()
import subprocess
import sys
import time

def main():
    process = subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(60)"]
    )
    
    try:
        
        print("Child Process Started")
        
        print("PID : ",process.pid)
        
        print("Waiting for 5 seconds")
        
        time.sleep(5)
        
    finally:
        
        if process.poll() is None:
            process.terminate()
            
            process.wait()
            
            print("Process Terminated")
            
    print("Return Code : ",process.returncode)
    
if __name__ == "__main__":
    main()
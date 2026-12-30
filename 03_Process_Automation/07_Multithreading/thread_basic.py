import threading
import time

def task(name):
    for i in range(1, 6):
        print(f"{name} : {i}")
        
        time.sleep(1)
        
def main():
    
    thread1 = threading.Thread(
        target=task,
        args=("Thread1",)
    )
    
    thread2 = threading.Thread(
        target=task,
        args=("Thread 2",)
    )
    
    thread1.start()
    thread2.start()
    
    thread1.join()
    thread2.join()
    
    print("All Threads Completed")
    
if __name__ == "__main__":
    main()
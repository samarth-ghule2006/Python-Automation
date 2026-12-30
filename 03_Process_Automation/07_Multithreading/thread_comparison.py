import threading
import time

def task():
    
    time.sleep(2)
    
def main():
    
    # Sequential Execution
    
    start = time.perf_counter()
    
    for i in range(3):
        task()
        
    end = time.perf_counter()
    
    print(f"Sequential Time : {end - start:.2f} seconds")
    
    # Multithreading Execution
    
    start = time.perf_counter()
    
    threads = []
    
    for i in range(3):
        thread = threading.Thread(target=task)
        
        threads.append(thread)
        
        thread.start()
        
    for thread in threads:
        thread.join()
        
    end = time.perf_counter()
    
    print(f"Multithreding Time : {end - start:.2f} seconds")
    

if __name__ == "__main__":
    main()
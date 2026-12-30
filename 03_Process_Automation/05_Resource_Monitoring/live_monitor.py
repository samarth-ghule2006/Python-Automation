import psutil
from datetime import datetime

def main():
    try:
        print("Live System Monitoring Started")
        
        print("Press Ctrl+C to stop\n")
        
        while True:
            cpu = psutil.cpu_percent(interval=1)
            
            memory = psutil.virtual_memory()
            
            current_time = datetime.now().strftime("%H:%M:%S")
            
            print(
                f"[{current_time}]"
                f"CPU : {cpu:.1f}% | "
                f"RAM : {memory.percent:.1f}%"
            )
            
    except KeyboardInterrupt:
        print("\nMonitoring Stopped")
        
if __name__ == "__main__":
    main()
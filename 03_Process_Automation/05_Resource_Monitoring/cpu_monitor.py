import psutil

def main():
    print("Physical Cores : ",psutil.cpu_count(logical=False))
    
    print("Logical CPUs : ", psutil.cpu_count(logical=True))
    
    cpu_usage = psutil.cpu_percent(interval=1)
    
    print("Overall CPU Usage : ", cpu_usage, "%")
    
    core_usage = psutil.cpu_percent(interval=1, percpu=True)
    
    print("\nIndividual CPU Utilization : ")
    
    for index, usage in enumerate(core_usage):
        print(f"CPU {index} : {usage}%")
        
if __name__ == "__main__":
    main()
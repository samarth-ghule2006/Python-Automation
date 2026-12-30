import psutil

def main():
    memory = psutil.virtual_memory()
    
    gib = 1024 ** 3
    
    print(f"Total RAM : {memory.total / gib:.2f} GiB")
    
    print(f"Used RAM : {memory.used / gib:.2f} GiB")
    
    print(f"Available RAM : {memory.available / gib:.2f} GiB")

    print(f"Free RAM : {memory.free / gib:.2f} GiB")

    print(f"RAM Utilization : {memory.percent}%")
    

if __name__ == "__main__":
    main()
import os 

def main():
    info = os.uname()
    
    print("OS Family : ", os.name)
    print("System Name : ", info.sysname)
    print("Host Name : ",info.nodename)
    print("Kernel Release : ",info.release)
    print("Architecture : ", info.machine)
    print("Logical CPUs : ",os.cpu_count())
    
if __name__ == "__main__":
    main()
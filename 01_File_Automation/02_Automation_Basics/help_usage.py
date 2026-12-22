import sys

def main():
    
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("Help")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Usage")
        else:
            DirectoryName = sys.argv[1]
            print("Directory Name is : ",DirectoryName)
    else:
        print("Invalid number of arguments")
        print("Use --h for help and --u for usage")
  

if __name__ == "__main__":
    main()
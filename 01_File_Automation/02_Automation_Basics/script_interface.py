import sys

def main():
    print("-------------------------------------------------------------")
    print("This script is used to perform automation tasks.")
    print("-------------------------------------------------------------")
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This script is used to perform automation tasks.") 
            print("You can provide a directory name as an argument to specify the target directory for the automation process.")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Usage: python FileName.py DirectoryName")
            print("DirectoyName should be absolute path")
        else:
            DirectoryName = sys.argv[1]
            print("Directory Name is : ",DirectoryName)
    else:
        print("Invalid number of arguments")
        print("Use --h for help and --u for usage")
        
    print("-------------------------------------------------------------")
    print("Thank you for using this Automation script.")
    print("-------------------------------------------------------------")
  

if __name__ == "__main__":
    main()
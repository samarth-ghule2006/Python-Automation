import sys
import os
import time
import schedule

def DirectoryScanner(DirectoryName):
    if os.path.exists(DirectoryName):
        print("Directory exists.")
        print("Directory scanning completed. The files in the directory have been logged to a file.")
        
        Border = "-"*50
        
        timestamp = time.ctime()
        LogFileName = "DirectoryScannerLog_" + timestamp.replace(" ", "_").replace(":", "-") + ".log"
        
        Ret = False
        Ret = os.path.isdir(DirectoryName)
        
        if(Ret == False):
            print("Automation Error : Provided path is not a directory.")
            return
        
        print("The log file name is : " + LogFileName)
        
        fobj = open(LogFileName, "w")
        
        fobj.write(Border + "\n")
        fobj.write("--- Welcome to the Directory Scanner Automation Script ---\n")
        fobj.write(Border + "\n\n")
        
        fobj.write("The files in the directory are : \n\n")
        
        fobj.write(Border + "\n")
        
        for FolderName, SubFolder, FileName in os.walk(DirectoryName):
            for fName in FileName:
                fName = os.path.join(FolderName, fName)
                fobj.write(fName + "\n")
                
                print(f"File Name : {fName} : {os.path.getsize(fName)} bytes")
                
        fobj.write(Border + "\n")
        fobj.write("Directory scanning completed.")
        fobj.write("Log file created successfully at : " + timestamp + "\n")
        fobj.write("\n" + Border + "\n")
        fobj.write("Thank you for using this Automation script.")
        fobj.close()
    else:
        print("Automation Error : Directory does not exist.")

def main():
    Border = "-"*60
    print(Border)
    print("---- Welcome to the Directory Scanner Automation Script ----")
    print(Border)
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This script is used to perform automation tasks.") 
            print("You can provide a directory name as an argument to specify the target directory for the automation process.")
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Usage: python FileName.py DirectoryName")
            print("DirectoryName should be absolute path")
        else:
            # schedule.every(1).minute.do(DirectoryScanner, sys.argv[1])
            DirectoryScanner(sys.argv[1])
            
            while True:
                schedule.run_pending()
                time.sleep(1)
            
    else:
        print("Invalid number of arguments")
        print("Use --h for help and --u for usage")
        
    print(Border)
    print("Thank you for using this Automation script.")
    print(Border)
  

if __name__ == "__main__":
    main()
    
# python DirectoryScanner1.py TestingFolder
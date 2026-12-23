import sys
import os
import hashlib

def CalculateCheckSum(FileName):
    fobj = open(FileName, "rb")
    
    hobj = hashlib.md5()
    
    Buffer = fobj.read(1024)
    
    while(len(Buffer) > 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)
        
    fobj.close()
    
    return hobj.hexdigest()
    
def FindDuplicate(DirectoryName):
    Ret = False
    
    Ret = os.path.exists(DirectoryName)
    
    if Ret == False:
        print("Path is not valid")
        return
    
    Ret = os.path.isdir(DirectoryName)
    
    if Ret == False:
        print("It is not a directory")
        return
    
    Duplicate = {}      # Dictionary
    
    Unique = 0
    Same = 0
    
    for FolderName, SubFolder, FileName in os.walk(DirectoryName):
        for fName in FileName:
            fName = os.path.join(FolderName, fName)
            CheckSum = CalculateCheckSum(fName)
            print("File Name : ",fName," CheckSum : ",CheckSum)

            if CheckSum in Duplicate:
                Same = Same + 1
                Duplicate[CheckSum].append(fName)
            else:
                Unique = Unique + 1
                Duplicate[CheckSum] = [fName]
                
    print("Total Unique Files : ",Unique)
    print("Total Duplicate Files : ",Same)
            
def main():
    FindDuplicate("Test")
    
if __name__ == "__main__":
    main()
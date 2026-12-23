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
    
    Duplicate = {}
    
    for FolderName, SubFolder, FileName in os.walk(DirectoryName):
        for fName in FileName:
            fName = os.path.join(FolderName, fName)
            CheckSum = CalculateCheckSum(fName)

            if CheckSum in Duplicate:
                Duplicate[CheckSum].append(fName)
            else:
                Duplicate[CheckSum] = [fName]
                
    return Duplicate
            
def DeleteDuplicate(DirectoryName):
    MyDict = FindDuplicate(DirectoryName)
    
    Result = filter(lambda X : len(X) > 1, MyDict.values())
    
    Count = 0
    TotalDeleted = 0
    
    for Value in Result:
        for Subvalue in Value:
            Count = Count + 1
            if Count > 1:
                print("Duplicate Found : ",Subvalue)
                TotalDeleted = TotalDeleted + 1
        Count = 0
        
    print("Total Files Deleted : ",TotalDeleted)
        
def main():
    DeleteDuplicate("Test")
    
if __name__ == "__main__":
    main()
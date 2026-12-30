import os
import getpass

def main():
    print("Username : ",getpass.getuser())
    print("User ID : ",os.getuid())
    print("Group ID : ",os.getgid())
    print("Home Directory : ",os.path.expanduser("~"))
    
if __name__ == "__main__":
    main()
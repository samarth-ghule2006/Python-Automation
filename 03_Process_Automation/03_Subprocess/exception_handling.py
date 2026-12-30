import subprocess
import sys

def main():
    try:
        subprocess.run(
            [sys.executable, "-c", "import sys; sys.exit(1)"],
            check=True
        )
        
        print("Command executed successfully")
        
    except subprocess.CalledProcessError as error:
        print("Command execution failed")
        print("Return Code : ", error.returncode)
        
    except FileNotFoundError:
        print("Command not found")
        
if __name__ == "__main__":
    main()
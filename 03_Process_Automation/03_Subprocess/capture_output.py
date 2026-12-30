import subprocess

def main():
    result = subprocess.run(
        ["echo", "Hello Samarth"],
        capture_output=True,
        text=True
    )
    
    print("Command : ", result.args)
    print("Output : ", result.stdout.strip())
    print("Error : ", result.stderr.strip())
    print("Return Code : ", result.returncode)
    
if __name__ == "__main__":
    main()
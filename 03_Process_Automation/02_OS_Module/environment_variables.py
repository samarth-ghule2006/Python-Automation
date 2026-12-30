import os

def main():
    print("User :", os.getenv("USER"))
    print("Home : ", os.getenv("HOME"))
    print("Shell : ", os.getenv("SHELL"))
    
    os.environ["APP_MODE"] = "Development"
    
    print("Application Mode : ", os.getenv("APP_MODE"))
    
    print("Model : ",os.getenv("MODEL_NAME", "default_model"))
    
    del os.environ["APP_MODE"]
    
    print("Application Mode : ", os.getenv("APP_MODE"))
    
    
if __name__ == "__main__":
    main()
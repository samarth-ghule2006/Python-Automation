import multiprocessing

counter = 0

def increment():
    
    global counter
    
    counter += 1
    
    print("Child Counter : ",counter)
    
    
def main():
    
    print("Parent Counter Before : ",counter)
    
    process = multiprocessing.Process(target=increment)
    
    process.start()
    process.join()
    
    print("Parent Counter After : ",counter)
    

if __name__ == "__main__":
    main()
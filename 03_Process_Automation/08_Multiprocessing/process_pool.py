from concurrent.futures import ProcessPoolExecutor
import os

def square(number):
    
    result = number ** 2
    
    print(
        f"Number : {number} | "
        f"PID : {os.getpid()}"
    )
    
    return result


def main():
    
    numbers = [1, 2, 3, 4, 5, 6]
    
    with ProcessPoolExecutor(max_workers=3) as executor:
        
        results = list(executor.map(square, numbers))
        
    print("Original Numbers : ",numbers)
    print("Squared Numbers : ",results)
    
    
if __name__ == "__main__":
    main()
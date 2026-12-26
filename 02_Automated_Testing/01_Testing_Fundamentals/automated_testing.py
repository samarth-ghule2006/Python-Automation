########################################################
# Automated Testing
########################################################

def Addition(a,b):
    return a+b

def main():
    assert Addition(10,20) == 30
    assert Addition(0,0) == 0
    assert Addition(-10,20) == 10
    assert Addition(-10,-20) == -30

    print("All test cases passed successfully")
    
if __name__ == "__main__":
    main()
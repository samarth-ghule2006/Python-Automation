########################################################
# Unit Testing
########################################################

def Addition(a,b):
    return a+b

def Subtraction(a,b):
    return a-b

def test_addition():
    assert Addition(10,20) == 30
    assert Addition(0,0) == 0
    assert Addition(-10,20) == 10
    
    print("Addition cases passed")
    
def test_subtraction():

    assert Subtraction(20, 10) == 10
    assert Subtraction(10, 20) == -10
    assert Subtraction(0, 0) == 0

    print("Subtraction tests passed")
    
def main():
    test_addition()
    test_subtraction()
    
if __name__ == "__main__":
    main()
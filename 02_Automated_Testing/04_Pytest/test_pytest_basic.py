########################################################
# Introduction to Pytest
########################################################

def Addition(A, B):
    return A + B

def test_positive_numbers():
    assert Addition(10, 20) == 30
    
def test_negative_numbers():
    assert Addition(-10, -20) == -30

def test_zero():
    assert Addition(0, 0) == 0
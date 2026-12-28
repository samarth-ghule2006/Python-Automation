########################################################
# Testing Explicitly Raised Exceptions
########################################################

import pytest

def SquareRoot(No):
    if No < 0:
        raise ValueError("Number cannot be negative")
        
    return No ** 0.5

def test_positive_number():
    assert SquareRoot(25) == 5
    
def test_zero():
    assert SquareRoot(0) == 0
    
def test_negative_number():
    with pytest.raises(ValueError):
        SquareRoot(-25)
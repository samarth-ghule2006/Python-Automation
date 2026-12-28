########################################################
# Basic Exception Testing
########################################################

import pytest

def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        10 / 0
        
def test_value_error():
    with pytest.raises(ValueError):
        int("Python")

def test_type_error():
    with pytest.raises(TypeError):
        10 + "Python"
        
def test_index_error():
    Data = [10,20,30]
    with pytest.raises(IndexError):
        Data[5]
        
def test_key_error():
    Data = {"Name" : "Samarth"}
    with pytest.raises(KeyError):
        Data["Age"]
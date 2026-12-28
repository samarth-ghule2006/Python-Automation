########################################################
# Testing Number Classification
########################################################

from number_service import ClassifyNumber
from number_service import CheckStatus

def test_positive():

    assert ClassifyNumber(10) == "Positive"
    
def test_negative():

    assert ClassifyNumber(-10) == "Negative"

def test_zero():

    assert ClassifyNumber(0) == "Zero"
    

def test_active():

    assert CheckStatus(True) == "Active"
    
def test_inactive():

    assert CheckStatus(False) == "Inactive"
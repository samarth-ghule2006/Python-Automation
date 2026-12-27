########################################################
# Assertions in Pytest
########################################################

def test_quality():
    assert 10 + 20 == 30
    
def test_inequality():
    assert 10 != 20
    
def test_boolean():
    assert 20 > 10
    
def test_membership():
    Data = [10, 20, 30]
    assert 20 in Data
    
def test_string():
    Name = "Python"
    assert Name.startswith("Py")
    
def test_list():
    Data = [10, 20, 30]
    assert len(Data) == 3
    
def test_none():
    Value = None
    assert Value is None
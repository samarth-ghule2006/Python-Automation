########################################################
# Basic Mocking
########################################################\

from unittest.mock import Mock

def test_mock_return_value():
    GetData = Mock(return_value=100)
    
    Result = GetData()
    
    assert Result == 100
    
    GetData.assert_called_once()
    
    
def test_mock_multiple_values():
    GetData = Mock(side_effect=[10,20,30])
    
    assert GetData() == 10
    assert GetData() == 20
    assert GetData() == 30

    assert GetData.call_count == 3
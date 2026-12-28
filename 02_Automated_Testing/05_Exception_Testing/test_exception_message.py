########################################################
# Testing Exception Messages
########################################################

import pytest

def ValidateMarks(Marks):
    if Marks < 0 or Marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    
    return Marks

def test_valid_marks():
    assert ValidateMarks(85) == 85
    
def test_negative_marks():
    with pytest.raises(
        ValueError,
        match="Marks must be between 0 and 100"
    ):
        ValidateMarks(150)
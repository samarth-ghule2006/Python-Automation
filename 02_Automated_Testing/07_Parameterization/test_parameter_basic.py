########################################################
# Basic Parameterized Testing
########################################################

import pytest

def CheckEven(No):
    return No % 2 == 0

@pytest.mark.parametrize("No, Expected", [
    (10, True),
    (7, False),
    (0, True),
    (-4, True),
    (-3, False),
    (100, True)
])

def test_check_even(No, Expected):
    assert CheckEven(No) == Expected
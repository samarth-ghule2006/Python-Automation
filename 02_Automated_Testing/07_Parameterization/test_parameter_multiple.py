########################################################
# Testing Multiple Parameters
########################################################

import pytest

def Addition(No1, No2):
    return No1 + No2

@pytest.mark.parametrize("No1, No2, Expected", [
    (10, 20, 30),
    (-10, -20, -30),
    (0, 0, 0),
    (-10, 20, 10),
    (100, 200, 300)
], ids=[
    "positive_numbers",
    "negative_numbers",
    "zero_values",
    "mixed_numbers",
    "large_numbers"
])

def test_addition(No1, No2, Expected):
    assert Addition(No1, No2) == Expected
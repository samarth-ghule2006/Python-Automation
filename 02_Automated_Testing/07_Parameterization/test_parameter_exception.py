########################################################
# Parameterized Exception Testing
########################################################

import pytest


def ValidateMarks(Marks):

    if Marks < 0 or Marks > 100:

        raise ValueError("Invalid marks")

    return Marks


@pytest.mark.parametrize("Marks", [
    0,
    50,
    85,
    100
])
def test_valid_marks(Marks):

    assert ValidateMarks(Marks) == Marks


@pytest.mark.parametrize("Marks", [
    -1,
    -50,
    101
])
def test_invalid_marks(Marks):

    with pytest.raises(ValueError, match="Invalid marks"):

        ValidateMarks(Marks)
########################################################
# Automated Testing Using Pytest
########################################################

from arithmetic import Addition
from arithmetic import Subtraction
from arithmetic import Multiplication
from arithmetic import Division


def test_addition():

    assert Addition(10, 20) == 30


def test_subtraction():

    assert Subtraction(20, 10) == 10


def test_multiplication():

    assert Multiplication(10, 20) == 200


def test_division():

    assert Division(20, 10) == 2
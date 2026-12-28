########################################################
# Shared Pytest Fixtures
########################################################

import pytest

@pytest.fixture
def student_data():
    return {
        "name" : "Samarth",
        "age" : 20,
        "marks" : [80, 90, 100]
    }
    
@pytest.fixture
def student_average(student_data):
    Marks = student_data["marks"]
    return sum(Marks) / len(Marks)
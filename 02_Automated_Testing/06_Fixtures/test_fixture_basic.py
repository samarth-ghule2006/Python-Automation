########################################################
# Basic Pytest Fixtures
########################################################

import pytest

@pytest.fixture
def sample_data():
    return [10,20,30]

def test_append(sample_data):
    sample_data.append(40)
    assert len(sample_data) == 4
    
def test_length(sample_data):
    assert len(sample_data) == 3
    
def test_sum(sample_data):
    assert sum(sample_data) == 60
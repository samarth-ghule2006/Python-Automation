########################################################
# Pytest Fixture Scope
########################################################

import pytest

@pytest.fixture(scope="function")
def sample_numbers():
    print("Fixture executed")
    return (10,20,30)

def test_total(sample_numbers):
    assert sum(sample_numbers) == 60
    
def test_count(sample_numbers):
    assert len(sample_numbers) == 3
########################################################
# Fixture Setup and Teardown
########################################################

import pytest

from io import StringIO

@ pytest.fixture
def sample_file():
    print("Setup executed")
    
    File = StringIO("Python")
    
    yield File
    
    File.close()
    
    print("Teardown executed")
    
def test_read(sample_file):
    assert sample_file.read() == "Python"
    
def test_file_status(sample_file):
    assert sample_file.closed is False
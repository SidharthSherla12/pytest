import pytest

@pytest.fixture(scope="module")
def counter():
    print("\nSETUP")
    return []

def test_one(counter):
    counter.append(1)
    assert counter == [1]

def test_two(counter):
    counter.append(2)
    assert counter == [1, 2]

from src.script import add, divide
import pytest

@pytest.mark.parametrize("a, b, result", [
    (2, 3, 5),
    (1, 4, 5),
    (5, 4, 9)
])
def test_add(a, b, result):
    assert add(a, b) == result

@pytest.mark.epam
def test_divide():
    with pytest.raises(ZeroDivisionError):
        divide(4, 0)
import pytest
from testutil import load_function


def test_fibonacci_cases():
    func = load_function("fibonacci", "fibonacci")
    assert func(0) == 0
    assert func(1) == 1
    assert func(10) == 55
    with pytest.raises(ValueError):
        func(-2)



import pytest
from testutil import load_function


def test_factorial_cases():
    func = load_function("factorial", "factorial")
    assert func(0) == 1
    assert func(1) == 1
    assert func(5) == 120
    with pytest.raises(ValueError):
        func(-1)



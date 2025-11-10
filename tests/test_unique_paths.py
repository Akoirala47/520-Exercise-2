import pytest
from testutil import load_function


def test_unique_paths_cases():
    func = load_function("unique_paths", "unique_paths")
    assert func(3, 7) == 28
    assert func(3, 2) == 3
    assert func(1, 10) == 1
    with pytest.raises(ValueError):
        func(0, 2)



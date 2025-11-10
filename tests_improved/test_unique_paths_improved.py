import pytest
from testutil import load_function


def test_unique_paths_small_grids_and_edges():
    func = load_function("unique_paths", "unique_paths")
    assert func(2, 2) == 2
    assert func(2, 3) == 3
    assert func(3, 3) == 6
    assert func(1, 1) == 1
    with pytest.raises(ValueError):
        func(-1, 5)
    with pytest.raises(ValueError):
        func(5, 0)


def test_unique_paths_rectangular():
    func = load_function("unique_paths", "unique_paths")
    assert func(2, 7) == 7
    assert func(7, 2) == 7



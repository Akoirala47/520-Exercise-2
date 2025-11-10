import pytest
from testutil import load_function


def test_two_sum_no_solution_raises():
    func = load_function("two_sum", "two_sum")
    with pytest.raises(ValueError):
        func([1, 2, 5], 100)


def test_two_sum_duplicate_values_earliest_lexicographic():
    func = load_function("two_sum", "two_sum")
    # Multiple pairs possible for target=6: (0,4) -> 1+5, (1,3) -> 2+4, (2,2) invalid
    # Earliest lexicographic among valid (i<j) is (0,4)
    assert func([1, 2, 3, 4, 5], 6) == (0, 4)


def test_two_sum_first_pair_not_last_seen_path():
    func = load_function("two_sum", "two_sum")
    # Ensure branch where an earlier seen complement is used rather than the latest element itself
    assert func([4, 1, 2, 3], 5) == (1, 2)



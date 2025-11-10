from testutil import load_function


def test_two_sum_cases():
    func = load_function("two_sum", "two_sum")
    assert func([2, 7, 11, 15], 9) == (0, 1)
    assert func([3, 2, 4], 6) == (1, 2)
    assert func([3, 3], 6) == (0, 1)
    assert func([1, 2, 3, 4, 5], 9) == (3, 4)



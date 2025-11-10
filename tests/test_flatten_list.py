from testutil import load_function


def test_flatten_list_cases():
    func = load_function("flatten_list", "flatten_list")
    assert func([1, [2, 3], 4]) == [1, 2, 3, 4]
    assert func([]) == []
    assert func([[1], [2], [3]]) == [1, 2, 3]
    assert func([1, [2, [3]], 4]) == [1, 2, [3], 4]



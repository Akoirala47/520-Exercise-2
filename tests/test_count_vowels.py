from testutil import load_function


def test_count_vowels_cases():
    func = load_function("count_vowels", "count_vowels")
    assert func("hello") == 2
    assert func("HELLO") == 2
    assert func("xyz") == 0
    assert func("aEiOu") == 5



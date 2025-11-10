from testutil import load_function


def test_reverse_string_cases():
    func = load_function("reverse_string", "reverse_string")
    assert func("abc") == "cba"
    assert func("") == ""
    assert func("racecar") == "racecar"
    assert func("Hello, World!") == "!dlroW ,olleH"



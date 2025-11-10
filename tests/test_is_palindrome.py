from testutil import load_function


def test_is_palindrome_cases():
    func = load_function("is_palindrome", "is_palindrome")
    assert func("A man, a plan, a canal: Panama") is True
    assert func("race a car") is False
    assert func("") is True
    assert func("0P") is False



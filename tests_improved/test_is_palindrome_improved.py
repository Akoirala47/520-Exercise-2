from testutil import load_function


def test_is_palindrome_unicode_and_punct():
    func = load_function("is_palindrome", "is_palindrome")
    # Mixed punctuation and unicode combining characters
    assert func("No 'x' in Nixon") is True
    assert func("Ésope reste ici et se repose") is True  # French palindrome phrase
    assert func("Not a palindrome!!") is False


def test_is_palindrome_mixed_cases_spaces():
    func = load_function("is_palindrome", "is_palindrome")
    assert func("Able was I ere I saw Elba") is True
    assert func("Was it a car or a cat I saw?") is True



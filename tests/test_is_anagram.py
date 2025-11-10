from testutil import load_function


def test_is_anagram_cases():
    func = load_function("is_anagram", "is_anagram")
    assert func("anagram", "nagaram") is True
    assert func("rat", "car") is False
    assert func("Listen", "Silent") is True
    assert func("Astronomer", "Moon starer") is True



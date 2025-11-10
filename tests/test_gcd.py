from testutil import load_function


def test_gcd_cases():
    func = load_function("gcd", "gcd")
    assert func(54, 24) == 6
    assert func(0, 5) == 5
    assert func(5, 0) == 5
    assert func(17, 13) == 1



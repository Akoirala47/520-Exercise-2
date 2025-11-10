def is_palindrome(s: str) -> bool:
            # BUG: does not strip non-alphanumeric characters
            t = s.lower()
            return t == t[::-1]



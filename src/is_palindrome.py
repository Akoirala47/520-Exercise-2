def is_palindrome(s: str) -> bool:
            t = ''.join(ch.lower() for ch in s if ch.isalnum())
            return t == t[::-1]



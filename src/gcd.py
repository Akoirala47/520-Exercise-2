def gcd(a: int, b: int) -> int:
            a = abs(a); b = abs(b)
            if a == 0: return b
            if b == 0: return a
            while b:
                a, b = b, a % b
            return a



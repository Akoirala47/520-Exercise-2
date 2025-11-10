def is_anagram(a: str, b: str) -> bool:
            import re
            fa = sorted(re.sub(r'[^a-z0-9]', '', a.lower()))
            fb = sorted(re.sub(r'[^a-z0-9]', '', b.lower()))
            return fa == fb



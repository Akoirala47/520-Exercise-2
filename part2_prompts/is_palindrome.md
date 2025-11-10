Prompt v1

Produce pytest unit tests that increase branch coverage for the function is_palindrome(s: str) -> bool which should:
- Return True if the string is a palindrome considering only alphanumeric characters and ignoring case.
- Treat empty string as palindrome.
Focus on tricky branches: punctuation, whitespace, numbers mixed with letters, Unicode with accents, and non‑ASCII letters. Avoid duplicates or tests equivalent to existing ones below:
- "A man, a plan, a canal: Panama" -> True
- "race a car" -> False
- "" -> True
- "0P" -> False

Return a single pytest file with 6–10 succinct tests.



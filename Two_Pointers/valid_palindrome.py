# https://leetcode.com/problems/valid-palindrome/
def is_palindrome(s: str) -> bool:
    s = ''.join([ch.lower() for ch in s if ch.isalnum()])
    rvs = s[::-1]
    return s == rvs

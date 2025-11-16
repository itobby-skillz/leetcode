# https://leetcode.com/problems/valid-parentheses/


def is_valid(s: str) -> bool:
    brackets = {')': '(', ']': '[', '}': '{'}
    stk = []

    for ch in s:
        if ch in brackets:
            if stk and stk[-1] == brackets[ch]:
                stk.pop()
            else:
                return False
        else:
            stk.append(ch)
    return True if not stk else False



# https://www.lintcode.com/problem/659/

# Input: ["lint","code","love","you"]
# Output: ["lint","code","love","you"]

# Our solution encoded string "4#lint4#code4#love3#you"

def encode(strs):
    res = ""
    for s in strs:
        res += f"{len(s)}#{s}"
    return res


def decode(_str):
    res, i = [], 0
    while i < len(_str):
        j = i
        while _str[j] != "#":
            j += 1
        length = int(_str[i:j])
        s = _str[j + 1:j + 1 + length]
        res.append(s)
        i = j + 1 + length
    return res

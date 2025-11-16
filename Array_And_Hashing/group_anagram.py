# https://leetcode.com/problems/group-anagrams/
from collections import defaultdict


def group_anagrams(strs):
    res = defaultdict(list) # {}

    for s in strs:
        count = [0] * 26
        for char in s:
            count[ord(char) - ord("a")] += 1

        res[tuple(count)].append(s)

        # if key in res:
        #     res[key].append(count)
        # else:
        #     res[key] = [s]
        #
    return res.values()

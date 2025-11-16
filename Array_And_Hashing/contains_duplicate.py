# https://leetcode.com/problems/contains-duplicate/description/
from typing import List


def contains_duplicate(nums: List[int]):
    hashset = set()

    for i in nums:
        if i in hashset:
            return True
        hashset.add(i)
    return False

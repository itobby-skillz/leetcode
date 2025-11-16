from collections import defaultdict
from typing import List


def get_longest(nums: List[int]) -> int:
    set_nums = set(nums)
    longest_count = 0
    for num in nums:
        if num - 1 not in set_nums:
            length = 0
            while num + length in set_nums:
                length += 1

            longest_count = max(longest_count, length)

    return longest_count


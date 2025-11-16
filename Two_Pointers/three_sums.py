# https://leetcode.com/problems/3sum/
from collections import defaultdict
from typing import List


def get_numbers(nums: List[int]) -> List[List[int]]:
    nums.sort()
    sums = []

    for i, curr in enumerate(nums):
        left, right = i + 1, len(nums) - 1

        # skip to next if duplicated
        if i > 0 and curr == nums[i - 1]:
            continue

        while left < right:
            sm = curr + nums[left] + nums[right]
            if sm == 0:
                sums.append([curr, nums[left], nums[right]])
                left += 1

                # skip to next if duplicate
                while nums[left] == nums[left - 1] and left < right:
                    left += 1

            elif sm > 0:
                right -= 1
            else:
                left += 1
    return sums




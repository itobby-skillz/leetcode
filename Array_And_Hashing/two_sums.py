# https://leetcode.com/problems/two-sum/

def two_sums(nums, target):
    prev_map = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in prev_map:
            return [i, prev_map[diff]]
        prev_map[n] = i

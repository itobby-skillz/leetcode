# https://leetcode.com/problems/trapping-rain-water/
from typing import List

# Formula is Min(MaxLength,MaxRight) - currentHeight


def trap(height: List[int]) -> int:
    if not height:
        return 0

    l, r = 0, len(height) - 1
    max_left, max_right = height[l], height[r]
    result = 0

    while l < r:
        if max_left < max_right:
            l += 1
            max_left = max(max_left, height[l])
            result += max_left - height[l]
        else:
            r -= 1
            max_right = max(max_right, height[r])
            result += max_right - height[r]

    return result

# https://leetcode.com/problems/container-with-most-water/
from typing import List


def max_area(heights: List[int]) -> int:
    result, left, right = 0, 0, len(heights) - 1

    while left < right:
        area = (right - left) * min(heights[right], heights[left])
        result = max(result, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return result



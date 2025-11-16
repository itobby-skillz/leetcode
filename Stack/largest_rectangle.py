from typing import List


def largest_area(self, heights: List[int]) -> int:
    stack = []  # (index,height)
    max_area = 0

    for i, h in enumerate(heights):
        start = i

        while stack and stack[-1][1] > h:
            index, height = stack.pop()
            max_area = max(max_area, height * (i - index))
            start = index
        stack.append((start, h))
    # compute for remaining non-popped heights
    for i, h in stack:
        max_area = max(max_area, h * (len(heights) - i))

    return max_area

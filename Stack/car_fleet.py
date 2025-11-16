from typing import List


class Solution:
    def car_fleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = []
        pairs = [[p,s] for p,s in zip(position, speed)]
        sorted_pairs = sorted(pairs, key=lambda x: x[0], reverse=True)

        for p, s in sorted_pairs:
            fleets.append((target - p)/s)
            if len(fleets) >= 2 and fleets[-1] <= fleets[-2]:
                fleets.pop()

        return len(fleets)









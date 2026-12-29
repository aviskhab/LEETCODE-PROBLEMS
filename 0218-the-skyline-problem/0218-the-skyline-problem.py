import heapq
from math import inf
from typing import List


class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        events = sorted({x for left, right, _ in buildings for x in (left, right)})
        max_heap = [(0, inf)]  # (-height, right_edge)
        n = len(buildings)
        i = 0
        result: List[List[int]] = []

        for x in events:
            while i < n and buildings[i][0] <= x:
                _, right, height = buildings[i]
                heapq.heappush(max_heap, (-height, right))
                i += 1

            while max_heap[0][1] <= x:
                heapq.heappop(max_heap)

            curr_h = -max_heap[0][0]
            if not result or result[-1][1] != curr_h:
                result.append([x, curr_h])

        return result
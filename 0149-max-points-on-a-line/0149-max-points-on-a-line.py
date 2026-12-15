from collections import defaultdict
import math
from typing import List


class Solution:

  def maxPoints(self, points: List[List[int]]) -> int:
    n = len(points)
    if n <= 2:
      return n

    res = 1

    for i in range(n):
      slopes = defaultdict(int)
      x1, y1 = points[i]

      for j in range(i + 1, n):
        x2, y2 = points[j]
        dx = x2 - x1
        dy = y2 - y1

        if dx == 0:
          slope = (1, 0)  # Vertical line
        elif dy == 0:
          slope = (0, 1)  # Horizontal line
        else:
          g = math.gcd(dx, dy)
          dx //= g
          dy //= g
          # Ensure dx is always positive for canonical representation
          if dx < 0:
            dx = -dx
            dy = -dy
          slope = (dy, dx)

        slopes[slope] += 1
        res = max(res, slopes[slope] + 1)

    return res
from math import inf
from typing import List


class Solution:

  def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
    m, n = len(dungeon), len(dungeon[0])

    # dp[j]: min HP required upon entering cell (i, j)
    dp = [inf] * (n + 1)
    dp[n - 1] = 1  # Need at least 1 HP after leaving the princess cell

    for i in range(m - 1, -1, -1):
      for j in range(n - 1, -1, -1):
        need = min(dp[j], dp[j + 1]) - dungeon[i][j]
        dp[j] = 1 if need <= 0 else need

    return dp[0]
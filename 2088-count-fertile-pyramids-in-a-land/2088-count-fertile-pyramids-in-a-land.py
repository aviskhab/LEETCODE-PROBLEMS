from typing import List


class Solution:

  def countPyramids(self, grid: List[List[int]]) -> int:
    def count(g: List[List[int]]) -> int:
      m, n = len(g), len(g[0])
      # Copy grid to use directly as the DP table
      dp = [row[:] for row in g]
      total = 0

      # Iterate bottom-up from the second-to-last row
      for i in range(m - 2, -1, -1):
        # Skip first and last columns as they cannot be an apex of height >= 2
        for j in range(1, n - 1):
          if dp[i][j] == 1:
            dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])
            total += dp[i][j] - 1

      return total

    # Sum upright pyramids + inverse pyramids
    return count(grid) + count(grid[::-1])
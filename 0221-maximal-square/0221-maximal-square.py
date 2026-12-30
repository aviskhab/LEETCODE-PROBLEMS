from typing import List


class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [0] * (n + 1)
        max_side = 0

        for i in range(m):
            prev_diag = 0
            row = matrix[i]
            for j in range(1, n + 1):
                temp = dp[j]  # pre-update top value becomes prev_diag for j + 1
                if row[j - 1] == "1":
                    dp[j] = min(dp[j], dp[j - 1], prev_diag) + 1
                    if dp[j] > max_side:
                        max_side = dp[j]
                else:
                    dp[j] = 0
                prev_diag = temp

        return max_side * max_side
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        def rob_range(start: int, end: int) -> int:
            prev2 = 0  # dp[i - 2]
            prev1 = 0  # dp[i - 1]
            for i in range(start, end + 1):
                prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
            return prev1

        return max(rob_range(0, n - 2), rob_range(1, n - 1))
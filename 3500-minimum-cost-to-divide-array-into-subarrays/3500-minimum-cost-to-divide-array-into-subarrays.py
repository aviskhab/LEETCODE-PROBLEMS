from itertools import accumulate
from math import inf
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)
    prefix_nums = list(accumulate(nums, initial=0))
    prefix_cost = list(accumulate(cost, initial=0))

    # dp[i]: minimum cost to divide nums[i..n-1] into subarrays
    dp = [inf] * n + [0]

    for i in range(n - 1, -1, -1):
      # Extra penalty charged once per split for all remaining cost from i to n-1
      suffix_penalty = k * (prefix_cost[n] - prefix_cost[i])

      for j in range(i, n):
        subarray_cost = prefix_nums[j + 1] * (
            prefix_cost[j + 1] - prefix_cost[i]
        )
        dp[i] = min(dp[i], subarray_cost + suffix_penalty + dp[j + 1])

    return dp[0]
from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    res = nums[0]
    cur_max = nums[0]
    cur_min = nums[0]

    for n in nums[1:]:
      # Store cur_max before overwriting it for the cur_min calculation
      candidates = (n, cur_max * n, cur_min * n)
      cur_max = max(candidates)
      cur_min = min(candidates)

      res = max(res, cur_max)

    return res
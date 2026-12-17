from typing import List


class Solution:

  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    # left[i]: longest arithmetic subarray ending at i
    left = [2] * n
    left[0] = 1
    for i in range(2, n):
      if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
        left[i] = left[i - 1] + 1

    # right[i]: longest arithmetic subarray starting at i
    right = [2] * n
    right[n - 1] = 1
    for i in range(n - 3, -1, -1):
      if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
        right[i] = right[i + 1] + 1

    ans = max(left)

    for i in range(n):
      # Case 1 & 2: Extend left or right run by 1
      if i > 0:
        ans = max(ans, left[i - 1] + 1)
      if i < n - 1:
        ans = max(ans, right[i + 1] + 1)

      # Case 3: Bridge both sides if an integer midpoint exists
      if 0 < i < n - 1:
        gap = nums[i + 1] - nums[i - 1]
        if gap % 2 == 0:
          diff = gap // 2
          curr_len = 3
          if i > 1 and nums[i - 1] - nums[i - 2] == diff:
            curr_len += left[i - 1] - 1
          if i < n - 2 and nums[i + 2] - nums[i + 1] == diff:
            curr_len += right[i + 1] - 1
          ans = max(ans, curr_len)

    return ans
from typing import List


class Solution:

  def longestSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    # left[i]: longest non-decreasing subarray ending at i
    left = [1] * n
    for i in range(1, n):
      if nums[i] >= nums[i - 1]:
        left[i] = left[i - 1] + 1

    # right[i]: longest non-decreasing subarray starting at i
    right = [1] * n
    for i in range(n - 2, -1, -1):
      if nums[i] <= nums[i + 1]:
        right[i] = right[i + 1] + 1

    ans = max(left)

    for i in range(n):
      a = left[i - 1] if i > 0 else 0
      b = right[i + 1] if i + 1 < n else 0

      if 0 < i < n - 1 and nums[i - 1] > nums[i + 1]:
        # Cannot bridge left and right; extend the longer side by 1
        ans = max(ans, a + 1, b + 1)
      else:
        # Bridge left and right (or extend at boundary)
        ans = max(ans, a + b + 1)

    return ans
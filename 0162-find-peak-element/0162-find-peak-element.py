from typing import List


class Solution:

  def findPeakElement(self, nums: List[int]) -> int:
    left, right = 0, len(nums) - 1

    while left < right:
      mid = (left + right) // 2

      if nums[mid] < nums[mid + 1]:
        # Ascending slope: a peak is guaranteed in the right half
        left = mid + 1
      else:
        # Descending slope: mid could be the peak, or it lies in the left half
        right = mid

    return left
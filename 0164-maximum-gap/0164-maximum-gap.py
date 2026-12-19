from math import inf
from typing import List


class Solution:

  def maximumGap(self, nums: List[int]) -> int:
    n = len(nums)
    if n < 2:
      return 0

    min_val, max_val = min(nums), max(nums)
    if min_val == max_val:
      return 0

    # Exact integer ceiling of (max_val - min_val) / (n - 1)
    value_range = max_val - min_val
    bucket_size = (value_range + n - 2) // (n - 1)
    bucket_count = value_range // bucket_size + 1

    bucket_min = [inf] * bucket_count
    bucket_max = [-inf] * bucket_count

    # Distribute elements into buckets, tracking only min and max per bucket
    for num in nums:
      idx = (num - min_val) // bucket_size
      if num < bucket_min[idx]:
        bucket_min[idx] = num
      if num > bucket_max[idx]:
        bucket_max[idx] = num

    # Scan consecutive non-empty buckets for the largest cross-bucket gap
    max_gap = 0
    prev_max = min_val

    for b_min, b_max in zip(bucket_min, bucket_max):
      if b_min == inf:
        continue
      max_gap = max(max_gap, b_min - prev_max)
      prev_max = b_max

    return max_gap
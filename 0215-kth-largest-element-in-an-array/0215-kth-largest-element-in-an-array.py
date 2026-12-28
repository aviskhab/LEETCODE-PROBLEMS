import random
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        target = len(nums) - k
        lo, hi = 0, len(nums) - 1

        while lo <= hi:
            pivot_idx = random.randint(lo, hi)
            nums[lo], nums[pivot_idx] = nums[pivot_idx], nums[lo]
            pivot = nums[lo]

            # [lo .. lt-1] < pivot, [lt .. gt] == pivot, [gt+1 .. hi] > pivot
            lt, i, gt = lo, lo + 1, hi
            while i <= gt:
                if nums[i] < pivot:
                    nums[lt], nums[i] = nums[i], nums[lt]
                    lt += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[i], nums[gt] = nums[gt], nums[i]
                    gt -= 1
                else:
                    i += 1

            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                return pivot

        return -1  # unreachable for valid 1 <= k <= len(nums)
from typing import List


class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: List[int], indexDiff: int, valueDiff: int
    ) -> bool:
        if indexDiff <= 0 or valueDiff < 0:
            return False

        width = valueDiff + 1
        buckets = {}

        for i, num in enumerate(nums):
            b = num // width

            if b in buckets:
                return True
            if (b - 1) in buckets and num - buckets[b - 1] <= valueDiff:
                return True
            if (b + 1) in buckets and buckets[b + 1] - num <= valueDiff:
                return True

            buckets[b] = num
            if i >= indexDiff:
                del buckets[nums[i - indexDiff] // width]

        return False
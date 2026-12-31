from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = cand2 = None
        cnt1 = cnt2 = 0

        # Pass 1: cancel triples of distinct elements
        for num in nums:
            if num == cand1:
                cnt1 += 1
            elif num == cand2:
                cnt2 += 1
            elif cnt1 == 0:
                cand1, cnt1 = num, 1
            elif cnt2 == 0:
                cand2, cnt2 = num, 1
            else:
                cnt1 -= 1
                cnt2 -= 1

        # Pass 2: verify exact counts against floor(n / 3)
        cnt1 = cnt2 = 0
        for num in nums:
            if num == cand1:
                cnt1 += 1
            elif num == cand2:
                cnt2 += 1

        threshold = len(nums) // 3
        res: List[int] = []
        if cnt1 > threshold:
            res.append(cand1)
        if cnt2 > threshold:
            res.append(cand2)
        return res
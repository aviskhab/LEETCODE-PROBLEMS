from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        # pre[v] holds the bitmask of all direct prerequisites u (u -> v)
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        full = size - 1
        dp = [-1] * size
        dp[0] = 0

        for mask in range(full):
            cur = dp[mask]
            if cur < 0:
                continue

            pos = mask.bit_count() + 1
            rem = full ^ mask
            while rem:
                lsb = rem & -rem
                rem ^= lsb
                v = lsb.bit_length() - 1
                if (mask & pre[v]) == pre[v]:
                    nxt = mask | lsb
                    cand = cur + score[v] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[full]
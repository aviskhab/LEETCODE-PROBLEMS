from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        if n < k * (k + 1) // 2 or n > k * (19 - k) // 2:
            return []

        result: List[List[int]] = []
        path: List[int] = []

        def dfs(start: int, slots: int, rem: int) -> None:
            if slots == 0:
                if rem == 0:
                    result.append(path.copy())
                return

            if rem > slots * (19 - slots) // 2:
                return

            for num in range(start, 11 - slots):
                if slots * (2 * num + slots - 1) // 2 > rem:
                    break
                path.append(num)
                dfs(num + 1, slots - 1, rem - num)
                path.pop()

        dfs(1, k, n)
        return result
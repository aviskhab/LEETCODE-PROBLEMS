from typing import List


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        L = 10
        n = len(s)
        if n <= L:
            return []

        encode = {"A": 0, "C": 1, "G": 2, "T": 3}
        mask = (1 << (2 * L)) - 1  # Keep lowest 20 bits

        bitmask = 0
        for i in range(L):
            bitmask = (bitmask << 2) | encode[s[i]]

        seen = {bitmask}
        added = set()
        result = []

        for i in range(L, n):
            bitmask = ((bitmask << 2) | encode[s[i]]) & mask
            if bitmask in seen:
                if bitmask not in added:
                    added.add(bitmask)
                    result.append(s[i - L + 1 : i + 1])
            else:
                seen.add(bitmask)

        return result
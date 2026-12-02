
class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:

        from functools import lru_cache

        if len(s1) != len(s2):
            return False

        @lru_cache(None)
        def solve(a, b):

            # Same strings
            if a == b:
                return True

            # Different character frequencies
            if sorted(a) != sorted(b):
                return False

            n = len(a)

            # Try every possible split
            for i in range(1, n):

                # Case 1: No swapping
                if (solve(a[:i], b[:i]) and
                    solve(a[i:], b[i:])):
                    return True

                # Case 2: Swapping
                if (solve(a[:i], b[n-i:]) and
                    solve(a[i:], b[:n-i])):
                    return True

            return False

        return solve(s1, s2)

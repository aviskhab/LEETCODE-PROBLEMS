class Solution:
    def hammingWeight(self, n: int) -> int:
        n &= 0xFFFFFFFF  # Prevents infinite loop on negative 32-bit inputs in Python
        count = 0
        while n:
            n &= n - 1
            count += 1
        return count
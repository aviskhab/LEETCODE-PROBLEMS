from math import isqrt


class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0

        is_prime = bytearray([1]) * n
        is_prime[0] = 0
        is_prime[1] = 0

        for p in range(2, isqrt(n - 1) + 1):
            if is_prime[p]:
                is_prime[p * p : n : p] = b"\x00" * len(range(p * p, n, p))

        return is_prime.count(1)
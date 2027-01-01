class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        pos = 1

        while pos <= n:
            high, rem = divmod(n, pos * 10)
            curr, low = divmod(rem, pos)

            count += high * pos
            if curr == 1:
                count += low + 1
            elif curr >= 2:
                count += pos

            pos *= 10

        return count
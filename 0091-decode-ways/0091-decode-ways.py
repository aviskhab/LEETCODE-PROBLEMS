
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        dp = [0] * (n + 1)

        # Empty string has one valid decoding
        dp[0] = 1

        for i in range(1, n + 1):

            # Check single digit
            if s[i - 1] != '0':
                dp[i] += dp[i - 1]

            # Check two digits
            if i >= 2:
                twoDigit = int(s[i - 2:i])

                if 10 <= twoDigit <= 26:
                    dp[i] += dp[i - 2]

        return dp[n]

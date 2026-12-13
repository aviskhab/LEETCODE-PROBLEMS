class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)
        n = len(s)
        # dp[i] = True if s[0:i] can be segmented into valid dictionary words
        dp = [False] * (n + 1)
        dp[0] = True  # Empty prefix is always valid
        
        max_len = max((len(w) for w in word_set), default=0)

        for i in range(1, n + 1):
            # Only look back up to max_len characters
            for j in range(max(0, i - max_len), i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break

        return dp[n]
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        n = len(s)
        # dp[i][j] is True if s[i..j] is a palindrome
        dp = [[False] * n for _ in range(n)]
        
        for end in range(n):
            for start in range(end + 1):
                if s[start] == s[end] and (end - start <= 2 or dp[start + 1][end - 1]):
                    dp[start][end] = True
        
        res = []
        path = []
        
        def backtrack(start: int):
            if start == n:
                res.append(path[:])
                return
            
            for end in range(start, n):
                if dp[start][end]:
                    path.append(s[start : end + 1])
                    backtrack(end + 1)
                    path.pop()
                    
        backtrack(0)
        return res
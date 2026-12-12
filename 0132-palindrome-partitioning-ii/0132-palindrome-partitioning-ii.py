class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        # cuts[i] = min cuts needed for substring s[0..i]
        cuts = list(range(n))
        
        def expand(left: int, right: int):
            while left >= 0 and right < n and s[left] == s[right]:
                # If palindrome starts at index 0, 0 cuts needed for s[0..right]
                new_cut = 0 if left == 0 else cuts[left - 1] + 1
                cuts[right] = min(cuts[right], new_cut)
                left -= 1
                right += 1
        
        for center in range(n):
            expand(center, center)      # Odd-length palindromes
            expand(center, center + 1)  # Even-length palindromes
            
        return cuts[-1]
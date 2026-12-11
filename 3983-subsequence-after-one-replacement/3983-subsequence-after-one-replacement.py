class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i] = earliest index in t where s[0..i-1] finishes matching (m if impossible)
        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i + 1] = j
            j += 1

        # Already a subsequence without any replacement
        if pref[n] < m:
            return True

        # suff[i] = latest index in t where s[i..n-1] starts matching (-1 if impossible)
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Check if replacing s[i] as a wildcard leaves at least 1 character in t between prefix and suffix
        for i in range(n):
            if pref[i] + 1 < suff[i + 1]:
                return True

        return False
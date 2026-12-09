
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        mp = {}

        # Store valid replacements
        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        n, m = len(s), len(sub)

        # Check every possible window
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j]:
                    if s[i + j] not in mp.get(sub[j], set()):
                        match = False
                        break

            if match:
                return True

        return False

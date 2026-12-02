
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # Union
        for a, b in pairs:
            ra = find(a)
            rb = find(b)

            if ra != rb:
                parent[ra] = rb

        # Group characters by root
        from collections import defaultdict
        groups = defaultdict(list)

        for i, ch in enumerate(s):
            groups[find(i)].append(ch)

        # Sort each component's characters in descending order
        for root in groups:
            groups[root].sort(reverse=True)

        # Construct answer
        ans = []

        for i in range(n):
            ans.append(groups[find(i)].pop())

        return ''.join(ans)

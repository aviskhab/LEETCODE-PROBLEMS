class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1

        for ch in s:
            if "0" <= ch <= "9":
                d = ord(ch) - 48
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
                if second == 8:
                    return 8

        return second
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        
        for i in range(1, len(res), 2):
            # Shift the previous character by the integer value at current odd index
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
            
        return "".join(res)

class Solution:
    def grayCode(self, n: int) -> List[int]:

        ans = []

        for i in range(1 << n):
            gray = i ^ (i >> 1)
            ans.append(gray)

        return ans

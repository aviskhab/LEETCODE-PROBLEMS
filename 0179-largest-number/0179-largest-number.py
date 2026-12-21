from functools import cmp_to_key
from typing import List


class Solution:

  def largestNumber(self, nums: List[int]) -> str:
    strs = [str(num) for num in nums]

    def compare(a: str, b: str) -> int:
      ab, ba = a + b, b + a
      if ab > ba:
        return -1
      if ab < ba:
        return 1
      return 0

    strs.sort(key=cmp_to_key(compare))

    # If the largest-placed chunk is "0", all chunks are "0"
    if strs[0] == "0":
      return "0"

    return "".join(strs)
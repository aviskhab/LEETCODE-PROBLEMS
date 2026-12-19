class Solution:

  def convertToTitle(self, columnNumber: int) -> str:
    res = []

    while columnNumber > 0:
      # Shift from 1-indexed [1..26] to 0-indexed [0..25] before every modulo
      columnNumber -= 1
      columnNumber, remainder = divmod(columnNumber, 26)
      res.append(chr(ord("A") + remainder))

    return "".join(res[::-1])
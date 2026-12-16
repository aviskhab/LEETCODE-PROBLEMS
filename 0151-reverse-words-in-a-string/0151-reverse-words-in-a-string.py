class Solution:

  def reverseWords(self, s: str) -> str:
    # s.split() handles leading/trailing spaces and collapses multiple spaces
    return " ".join(s.split()[::-1])
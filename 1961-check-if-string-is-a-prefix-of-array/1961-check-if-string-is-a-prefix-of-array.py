from typing import List


class Solution:

  def isPrefixString(self, s: str, words: List[str]) -> bool:
    i = 0
    n = len(s)

    for word in words:
      # Check if word matches s starting at index i
      if not s.startswith(word, i):
        return False

      i += len(word)

      # Exact match reached at a complete word boundary
      if i == n:
        return True

    return False
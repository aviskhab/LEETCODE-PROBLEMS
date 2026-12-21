from functools import cache


class Solution:

  def possiblyEquals(self, s1: str, s2: str) -> bool:
    n, m = len(s1), len(s2)

    @cache
    def dfs(i: int, j: int, diff: int) -> bool:
      if i == n and j == m:
        return diff == 0

      # 1. Expand digits in s1 only when s1 is not ahead (keeps diff <= 999)
      if i < n and s1[i].isdigit() and diff <= 0:
        val = 0
        for k in range(i, min(i + 3, n)):
          if not s1[k].isdigit():
            break
          val = val * 10 + int(s1[k])
          if dfs(k + 1, j, diff + val):
            return True
        return False

      # 2. Expand digits in s2 only when s2 is not ahead (keeps diff >= -999)
      if j < m and s2[j].isdigit() and diff >= 0:
        val = 0
        for k in range(j, min(j + 3, m)):
          if not s2[k].isdigit():
            break
          val = val * 10 + int(s2[k])
          if dfs(i, k + 1, diff - val):
            return True
        return False

      # 3. Consume a literal letter in s1 against s2's wildcard lead
      if diff < 0:
        return i < n and dfs(i + 1, j, diff + 1)

      # 4. Consume a literal letter in s2 against s1's wildcard lead
      if diff > 0:
        return j < m and dfs(i, j + 1, diff - 1)

      # 5. diff == 0 and neither char is a digit: literals must match
      return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

    return dfs(0, 0, 0)
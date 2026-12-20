class Solution:

  def subArrayRanges(self, nums: List[int]) -> int:
    n = len(nums)

    def sum_of_extremes(is_max: bool) -> int:
      total = 0
      stack = []

      for i in range(n + 1):
        # Flush on sentinel i == n; keep left boundary strict and right non-strict
        while stack and (
            i == n
            or (
                nums[stack[-1]] <= nums[i]
                if is_max
                else nums[stack[-1]] >= nums[i]
            )
        ):
          mid = stack.pop()
          left = stack[-1] if stack else -1
          total += nums[mid] * (mid - left) * (i - mid)

        if i < n:
          stack.append(i)

      return total

    return sum_of_extremes(True) - sum_of_extremes(False)
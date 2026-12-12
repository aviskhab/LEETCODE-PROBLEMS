class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        limit = 10**5
        
        return max(
            nums[-1] * nums[-2] * limit,   # Two largest * 10^5
            nums[0] * nums[1] * limit,     # Two smallest * 10^5
            nums[0] * nums[-1] * -limit    # Smallest * largest * -10^5
        )
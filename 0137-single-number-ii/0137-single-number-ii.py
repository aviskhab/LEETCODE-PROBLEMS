class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ones, twos = 0, 0
        
        for num in nums:
            # Add num to 'ones' if it's not already in 'twos'
            ones = (ones ^ num) & ~twos
            # Add num to 'twos' if it's not in the updated 'ones'
            twos = (twos ^ num) & ~ones
            
        return ones
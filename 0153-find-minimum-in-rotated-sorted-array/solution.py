import math
class Solution:
    def findMin(self, nums: list[int]) -> int:
        l = 0
        r = len(nums) - 1
        min_number = math.inf
        while r >= l:
            m = (r + l) // 2
            if nums[m] >= nums[r]:
                min_number = min(min_number, nums[l])
                l = m + 1    
            else:
                r = m
        return min_number

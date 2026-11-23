class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while r >=  l:
            m = (r + l) // 2
            if nums[m] == target:
                return m
            elif nums[m] > nums[r]:
                if nums[m] > target >= nums[l]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        return -1



        

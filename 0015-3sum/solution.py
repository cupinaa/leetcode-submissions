class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(len(nums) - 1):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            m = nums[i]
            l = i + 1
            r = len(nums) - 1
            while r > l:
                total = m + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                elif total == 0:
                    result.append([nums[l], m, nums[r]])
                    r -= 1
                    l += 1
                    while r > l and nums[l] == nums[l - 1]:
                            l += 1
        return result


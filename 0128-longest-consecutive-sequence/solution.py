class Solution(object):
    def longestConsecutive(self, nums):
        s = set(nums)
        if not nums:
            return 0
        max_counter = 1
        for n in s:
            cur = n
            if n-1 not in s:
                counter = 1
                while cur + 1 in s:
                    cur += 1
                    counter += 1
                if max_counter < counter:
                    max_counter = counter
        return max_counter

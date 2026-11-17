class Solution(object):
    def containsDuplicate(self, nums):
        s = set()
        for number in nums:
            if number in s:
                return True
            else:
                s.add(number)
        return False
        

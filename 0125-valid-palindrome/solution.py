class Solution(object):
    def isPalindrome(self, s):
        l = 0
        r = len(s) - 1
        while r > l:
            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue
            if s[l].lower() == s[r].lower():
                r -= 1
                l += 1
            else:
                return False
        return True
        

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        subs = 0
        l = 0
        r = 0
        se = set()
        while r < len(s):
            while s[r] in se:
                se.remove(s[l])
                l += 1
            se.add(s[r])
            subs = max(subs, (r - l + 1))
            r += 1
        return subs

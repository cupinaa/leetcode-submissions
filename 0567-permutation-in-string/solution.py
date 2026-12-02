class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        d1 = {}
        d2 = {}
        for k in s1:
            d1[k] = d1.get(k, 0) + 1
        l = 0
        r = len(s1) - 1
        for i in range(l, r + 1):
            d2[s2[i]] = d2.get(s2[i], 0) + 1

        while r < len(s2):
            if d1 == d2:
                return True
            d2[s2[l]] -= 1
            if d2[s2[l]] == 0:
                del d2[s2[l]]
            r += 1
            l += 1
            if r < len(s2):
                d2[s2[r]] = d2.get(s2[r], 0) + 1
        return False


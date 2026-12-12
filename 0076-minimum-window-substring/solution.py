class Solution:     
    def is_valid(self, window, need):
        for x in need:                         
            if window.get(x, 0) < need[x]:     
                return False                   
        return True      
    
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1

        window = {}
        l = 0
        best = ""

        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0) + 1

            while self.is_valid(window, need):
                if best == "" or r - l + 1 < len(best):
                    best = s[l:r + 1]
                window[s[l]] -= 1
                l += 1

        return best
        

                    

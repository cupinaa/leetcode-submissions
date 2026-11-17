class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        else:
            ds = {}
            dt = {}
            for char in s:
                if char in ds:
                    ds[char] += 1
                else:
                    ds[char] = 1
            
            for char in t:
                if char in dt:
                    dt[char] += 1
                else:
                    dt[char] = 1
            
            return ds == dt
               
      

      
    
    
        
        

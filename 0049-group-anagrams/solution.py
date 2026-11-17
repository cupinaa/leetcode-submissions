class Solution(object):
    def groupAnagrams(self, strs):
        d = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in d:
                d[key].append(word)
            else:
                d[key] = [word]
        result = []
        for k in d:
            result.append(d[k])
        
        return result

        

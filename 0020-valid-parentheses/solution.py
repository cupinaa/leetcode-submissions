class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {")": "(", "]": "[", "}": "{"}
        for b in s:
            if b in d and len(stack)> 0 and d[b] == stack[-1]:
                stack.pop()
            else:
                stack.append(b)
        if len(stack) == 0:
            return True
        else:
            return False

        

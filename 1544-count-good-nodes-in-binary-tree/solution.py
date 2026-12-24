# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self, node, max_val):
        if not node:
            return 0
        if node.val >= max_val:
            good = 1
            max_val = node.val
        else:
            good = 0
        l = self.dfs(node.left, max_val)
        r = self.dfs(node.right, max_val)
        return good + l + r
        
    
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root, root.val)
        

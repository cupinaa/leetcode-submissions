# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self, root, res):
        if not root:
            return 0
        lm = self.dfs(root.left, res)
        rm = self.dfs(root.right, res)
        lm = max(lm, 0)
        rm = max(rm, 0)
        res[0] = max(res[0], root.val + lm + rm)
        return root.val + max(lm, rm)

    def maxPathSum(self, root: TreeNode | None) -> int:
        res = [root.val]
        self.dfs(root, res)
        return res[0]
        

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def valid(self, node, c, f):
        if not node:
            return True
        if c > node.val > f:
            return self.valid(node.left, node.val, f) and self.valid(node.right, c, node.val)
        else:
            return False
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.valid(root, float("inf"), float("-inf"))

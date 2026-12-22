# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def depth(root: Optional[TreeNode]):
            if not root: return 0
            left = depth(root.left)
            if  left == -1: return -1
            right = depth(root.right)
            if right == -1: return -1
            if abs(left-right)>1: return -1
            else: return max(left,right)+1
        res = depth(root)
        return res>-1
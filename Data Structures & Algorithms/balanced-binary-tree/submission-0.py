# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        flag = 0
        def depth(root: Optional[TreeNode]):
            nonlocal flag
            if not root: return 0
            left = depth(root.left)
            right = depth(root.right)
            if left == -1 or right == -1:
                flag = -1
                return flag
            if abs(left-right)>1: 
                flag = -1
                return flag
            else:
                return max(left,right)+1
        depth(root)
        return True if flag>-1 else False
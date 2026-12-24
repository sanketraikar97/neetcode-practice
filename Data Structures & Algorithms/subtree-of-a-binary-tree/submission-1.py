# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same_tree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
            if not root and not subRoot: return True
            if not root or not subRoot: return False
            if root.val != subRoot.val: return False
            left = same_tree(root.left,subRoot.left)
            right = same_tree(root.right,subRoot.right)
            return left and right

        if not root and not subRoot: return True
        if not root or not subRoot: return False
        res = same_tree(root,subRoot)
        if not res:
            left = self.isSubtree(root.left,subRoot)
            if left: return True
            right = self.isSubtree(root.right,subRoot)
            if right: return True
        return res
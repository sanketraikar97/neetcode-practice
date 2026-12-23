# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def bfs(root):
            if root: dq = deque([root])
            else: return [] 
            res = [root.val]
            while dq:
                node = dq.popleft()
                # res.append(node.val)
                if node.left:
                    dq.append(node.left)
                    res.append(node.left.val)
                else:
                    res.append('null')
                if node.right:
                    dq.append(node.right)
                    res.append(node.right.val)
                else:
                    res.append('null')
            return res
        res_p = bfs(p)
        print(res_p)
        res_q = bfs(q)
        print(res_q)
        if len(res_p)!=len(res_q): return False
        for pe,qe in zip(res_p,res_q):
            if pe != qe:return False
        return True
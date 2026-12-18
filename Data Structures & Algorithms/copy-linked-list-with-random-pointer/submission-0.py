"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copy_dict = {}
        curr = head
        new_head = Node(0)
        new_curr = new_head
        while curr:
            copy_dict[curr] = Node(curr.val,curr.next,curr.random)
            curr = curr.next
        curr = head
        while curr:
            new_curr.next = copy_dict.get(curr)
            new_curr = new_curr.next
            new_curr.next = copy_dict.get(curr.next,None)
            new_curr.random = copy_dict.get(curr.random,None)
            curr = curr.next
        return new_head.next
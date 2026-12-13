# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        length,count = 0,0
        curr = head
        stack = []
        while curr:
            length += 1
            curr = curr.next
        start = length//2
        curr = head
        while curr:
            count += 1
            if count > start: stack.append(curr)
            curr = curr.next
        curr = head
        res = ListNode()
        for i in range(start):
            top = stack[-1]
            res.next = curr
            res = res.next
            curr = curr.next
            res.next = top
            res = res.next
            stack.pop()
        if stack:
            res.next = stack.pop()
            res = res.next
        res.next = None
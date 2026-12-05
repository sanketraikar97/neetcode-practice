# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        sp = head
        fp = head
        if not head:
            return False
        while fp.next:
            sp = sp.next
            fp = fp.next.next
            if sp == fp:
                return True
            elif not fp:
                return False
        return False
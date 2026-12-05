# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        fp = head
        dummy = ListNode(0,next=head)
        sp = dummy
        count = 0
        if not head or not head.next:
            return None
        while fp.next:
            count+=1
            if count >= n:
                sp = sp.next
            fp = fp.next
        sp.next = sp.next.next
        return dummy.next
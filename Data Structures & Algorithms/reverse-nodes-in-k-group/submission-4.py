# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse_window(self,slow:Optional[ListNode],end:Optional[ListNode]) -> Optional[ListNode]:
        prev = end
        curr = slow
        while curr != end:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        slow,fast = head,head
        prev_tail = dummy
        while fast:
            for i in range(k-1):
                fast = fast.next
                if not fast: break
            if fast:
                next_head = fast.next
                new_head = self.reverse_window(slow,next_head)
                prev_tail.next = new_head
                prev_tail = slow
                slow = next_head
                fast = next_head
            # prev_tail.next = slow
        return dummy.next
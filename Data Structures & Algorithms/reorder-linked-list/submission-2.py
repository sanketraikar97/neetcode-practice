# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def find_mid(self,head: Optional[ListNode]):
        slow,fast = head,head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
    def reverse_mid(self,mid:Optional[ListNode]):
        prev = None
        while mid:
            next = mid.next
            mid.next = prev
            prev = mid
            mid = next
        return prev
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid = self.find_mid(head)
        prev = self.reverse_mid(mid)
        curr = head
        while curr:
            next_curr = curr.next
            curr.next = prev
            next_prev = prev.next
            prev.next = next_curr
            curr = next_curr
            prev = next_prev
            if curr == mid:
                curr.next = None
                break

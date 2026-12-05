# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find the middle node count
        fast = head
        slow = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # Split the linked list into 2 linked lists based on mid node
        right = slow.next
        slow.next = None

        # Reverse the 2nd half
        prev = None
        curr = right
        nxt = right
        while curr:
            nxt = nxt.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        p1 = head
        p2 = prev
        while p1 and p2:
            n1 = p1.next
            n2 = p2.next
            p1.next = p2
            p2.next = n1
            p1 = n1
            p2 = n2
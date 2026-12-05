# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        temp = head
        last = None
        dummy = ListNode(0, head)
        while temp:
            prev_last = last
            last = temp
            start = temp
            check = temp
            for i in range(k):
                if not check:
                    return dummy.next
                check = check.next

            for i in range(k):
                if i == 0:
                    prev = None
                next_node = temp.next
                temp.next = prev
                prev = temp
                temp = next_node
            if prev_last:
                prev_last.next = prev
            if start == head:
                dummy.next = prev
            start.next = temp
        return dummy.next
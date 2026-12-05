# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        t1 = l1
        t2 = l2
        curr = dummy
        carry = 0
        while t1 or t2:
            total = carry
            if t1:
                total+=t1.val
            if t2:
                total+=t2.val
            node = ListNode(total%10)
            carry = total//10
            curr.next = node
            curr = curr.next
            if t1:
                t1 = t1.next
            if t2:
                t2 = t2.next
        if carry:
            carry_node = ListNode(carry)
            curr.next = carry_node
        return dummy.next
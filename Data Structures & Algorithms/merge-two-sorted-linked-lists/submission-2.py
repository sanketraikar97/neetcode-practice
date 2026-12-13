# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        c1,c2 = list1,list2
        if not list1: return list2
        elif not list2: return list1
        
        nh = head = ListNode()
        while c1 and c2:
            if c1.val < c2.val:
                head.next = c1
                c1 = c1.next
            else:
                head.next = c2
                c2 = c2.next
            head = head.next
        head.next = c1 if c1 else c2
        return nh.next
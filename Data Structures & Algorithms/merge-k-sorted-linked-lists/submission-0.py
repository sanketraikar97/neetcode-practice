# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        heap = []
        for i,node in enumerate(lists):
            if node: heapq.heappush(heap,(node.val,i,node))
        
        while heap:
            top = heapq.heappop(heap)
            node = top[2]
            tail.next = node
            tail = tail.next
            np = tail.next
            if np: heapq.heappush(heap,(np.val,top[1],np))
        
        return dummy.next
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow,fast = 0,0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        p,q = 0,slow
        while p!=q:
            p = nums[p]
            q = nums[q]
        return p
class Solution:
    def findMin(self, nums: List[int]) -> int:
        n=len(nums)
        l=0
        h=n-1
        while l<=h:
            mid = l+(h-l)//2
            prv = (mid+n-1)%n
            nxt = (mid+1)%n
            if nums[l]<=nums[h]:
                return nums[l]
            if nums[mid]<=nums[prv] and nums[mid]<=nums[nxt]:
                return nums[mid]
            elif nums[l]<=nums[mid]:
                l=mid+1
            elif nums[mid]<=nums[h]:
                h=mid-1
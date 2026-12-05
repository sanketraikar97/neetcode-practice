class Solution:
    def binary_search(self,arr,low,high,target) -> int:
        while low<=high:
            mid = low+(high-low)//2
            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                high = mid-1
            else:
                low = mid+1
        return -1
    def search(self, nums: List[int], target: int) -> int:
        n=len(nums)
        l=0
        h=n-1
        while l<=h:
            mid = l+(h-l)//2
            prv = (mid+n-1)%n
            nxt = (mid+1)%n
            if nums[l] <= nums[h]:
                min_idx = l
                break
            if nums[prv]>=nums[mid] and nums[nxt]>=nums[mid]:
                min_idx = mid
                break
            elif nums[l]<=nums[mid]:
                l = mid+1
            elif nums[mid]<=nums[h]:
                h = mid-1
        r1 = self.binary_search(nums,0,min_idx-1,target)
        r2 = self.binary_search(nums,min_idx,n-1,target)
        if r1>-1:
            return r1
        elif r2>-1:
            return r2
        else:
            return-1
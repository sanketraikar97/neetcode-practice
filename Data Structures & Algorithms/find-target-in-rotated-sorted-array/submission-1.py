class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n=len(nums)
        l=0
        h=n-1
        while l<=h:
            mid = l+(h-l)//2
            if target == nums[mid]:
                return mid
            elif nums[l]<=nums[mid]:
                if nums[l]<=target<=nums[mid]:
                    h = mid-1
                else:
                    l = mid+1
            elif nums[mid]<=nums[h]:
                if nums[mid]<=target<=nums[h]:
                    l = mid+1
                else:
                    h = mid-1
        return -1
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)
        while l<=r:
            m = (l+r)//2
            if l==r and target == nums[l]:
                return l
            elif m == l or m == r:
                if nums[m]==target: return m
                return -1
            if nums[m]==target:
                return m
            elif nums[m]<target:
                l = m
            elif nums[m]>target:
                r = m
            #else:
            #    return -1
        return -1
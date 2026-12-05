class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l,r=0,0
        res,max_arr = [],[]
        for i  in range(k):
            while max_arr and nums[i] > max_arr[-1]:
                max_arr.pop()
            max_arr.append(nums[i])
        res.append(max_arr[0])
        r = i+1
        while r < len(nums):
            if nums[l] == max_arr[0]:
                max_arr.pop(0)
            while max_arr and nums[r] > max_arr[-1]:
                max_arr.pop()
            max_arr.append(nums[r])
            res.append(max_arr[0])
            l += 1
            r += 1
        return res
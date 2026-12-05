class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        l,r=0,0
        res,max_arr = [],deque()
        for i  in range(k):
            while max_arr and nums[i] > nums[max_arr[-1]]:
                max_arr.pop()
            max_arr.append(i)
        res.append(nums[max_arr[0]])
        r = i+1
        while r < len(nums):
            if nums[l] == nums[max_arr[0]]: max_arr.popleft()
            while max_arr and nums[r] > nums[max_arr[-1]]:
                max_arr.pop()
            max_arr.append(r)
            res.append(nums[max_arr[0]])
            l += 1
            r += 1
        return res
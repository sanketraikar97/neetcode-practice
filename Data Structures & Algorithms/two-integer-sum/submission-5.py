class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d_idx = {}
        for i in range(len(nums)):
            num = nums[i]
            diff = target-num
            if diff in d_idx:
                return([d_idx[diff],i])
            else:
                d_idx[num] = i
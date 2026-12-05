class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_n={}
        for i in range(len(nums)):
            num = nums[i]
            diff = target - num
            if diff in dict_n:
                return [dict_n[diff],i]
            else:
                dict_n[num] = i
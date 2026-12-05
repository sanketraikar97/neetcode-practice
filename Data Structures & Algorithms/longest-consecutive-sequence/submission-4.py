class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:return 0
        check = set(nums)
        sort_nums=sorted(check)
        max_len,curr_len = 1,1
        for num in sort_nums:
            if num+1 in check:
                curr_len+=1
                max_len = max(max_len,curr_len)
            else:
                curr_len=1
        return max_len
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:return 0
        check = sorted(set([n for n in nums]))
        max_len,curr_len = 1,1
        for num in check:
            if num+1 in check:
                curr_len+=1
            else:
                max_len = max(max_len,curr_len)
                curr_len=1
        return max_len
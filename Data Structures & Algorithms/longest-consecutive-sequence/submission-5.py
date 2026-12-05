class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        hash_set = set(nums)
        max_count = 1
        for num in hash_set:
            if num-1 in hash_set: continue
            search = num+1
            curr = 1
            while search in hash_set:
                curr+=1
                search+=1
            max_count = max(curr,max_count)
        return max_count
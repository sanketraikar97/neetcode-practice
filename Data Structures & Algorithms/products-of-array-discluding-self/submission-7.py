class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix,suffix,res =[],[],[]
        n = len(nums)
        for i in range(n):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(prefix[i-1]*nums[i-1])
        
        for i in range(n-1,-1,-1):
            if i == n-1:
                suffix.append(1)
            else:
                suffix.append(suffix[n-i-2]*nums[i+1])
        
        for i in range(n):
            res.append(prefix[i]*suffix[n-i-1])
        
        return res
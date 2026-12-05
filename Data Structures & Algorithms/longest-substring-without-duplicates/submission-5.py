class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res=0
        i=0
        j=0
        k=0
        mp_count={}
        mp_idx={}
        while j < len(s):
            mp_count[s[j]] = mp_count.get(s[j],0) + 1
            if mp_count[s[j]] == 1:
                mp_idx[s[j]] = j
                res = max(res,j-i+1)
            elif mp_count[s[j]] > 1:
                i = mp_idx[s[j]]+1
                mp_idx[s[j]] = j
            while k < i:
                mp_count[s[k]] -= 1
                if mp_count[s[k]] == 0:
                    del mp_count[s[k]]
                k+=1
            j+=1
        return res
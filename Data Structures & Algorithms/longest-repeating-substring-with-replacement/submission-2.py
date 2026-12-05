class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res=0
        i=0
        j=0
        max_count=0
        mp={}
        while j < len(s):
            mp[s[j]] = mp.get(s[j],0)+1
            max_count = max(max_count,mp[s[j]])
            updates = j-i+1-max_count
            if updates <= k:
                res = max(res,j-i+1)
            else:
                mp[s[i]] -= 1
                i+=1
            j+=1
        return res
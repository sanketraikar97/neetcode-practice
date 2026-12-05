class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i=0
        j=0
        k=len(s1)
        mp={}
        for c in s1:
            mp[c] = mp.get(c,0)+1
        c_mp = len(mp.keys())
        while j<len(s2):
            if s2[j] in mp.keys():
                mp[s2[j]] -= 1
                if mp[s2[j]] == 0:
                    c_mp -= 1
            if j-i+1 < k:
                j+=1
            elif j-i+1 == k:
                if c_mp == 0:
                    return True
                elif s2[i] in mp.keys():
                    mp[s2[i]] += 1
                    if mp[s2[i]] == 1:
                        c_mp += 1
                i += 1
                j += 1
        return False
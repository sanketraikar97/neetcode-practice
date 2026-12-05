class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mp={}
        i=0
        j=0
        start = -1
        min_len = float('inf')
        for c in t:
            mp[c] = mp.get(c,0)+1
        
        c_mp = len(mp.keys())
        while j < len(s):
            if s[j] in mp.keys():
                mp[s[j]] -= 1
                if mp[s[j]] == 0:
                    c_mp -= 1
            if c_mp == 0:
                # Shrink the window size to finding the minimum size matching the condn
                while c_mp == 0:
                    curr_len = j-i+1
                    if min_len > curr_len:
                        min_len = curr_len
                        start = i
                    if s[i] in mp:
                        mp[s[i]] += 1
                        if mp[s[i]] == 1:
                            c_mp += 1
                    i +=1
            j += 1
        return "" if start == -1 else s[start:start+min_len]
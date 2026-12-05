class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t): return ''
        left,right,missing,start,end = 0,0,0,0,0
        best_len = len(s)+1
        counts ={}
        for char in t:
            if char not in counts: missing += 1
            counts[char] = counts.get(char,0)+1
        while right<len(s):
            if s[right] in counts:
                counts[s[right]] -= 1
                if counts[s[right]] == 0: missing -= 1
            
            while missing == 0:
                if right-left+1 < best_len:
                    start = left
                    end = right+1
                    best_len = right-left+1
                if s[left] in counts.keys():
                    counts[s[left]] += 1
                    if counts[s[left]] == 1:
                        missing += 1
                left += 1
            right += 1
        if best_len == len(s)+1:
            return ''
        else:
            return s[start:end]
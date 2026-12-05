class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left,right=0,0
        counts={}
        max_len = 0
        while right<len(s):
            counts[s[right]] = counts.get(s[right],0)+1
            max_count = max(counts.values())
            length = right-left+1
            if length-max_count <= k:
                max_len = max(max_len,length)
                right += 1
            else:
                while left <= right and length-max_count > k:
                    counts[s[left]] = counts.get(s[left])-1
                    left +=1
                    max_count = max(counts.values())
                    length = right-left+1
                right += 1
        return max_len
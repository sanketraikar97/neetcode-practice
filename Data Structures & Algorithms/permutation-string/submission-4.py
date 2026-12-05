class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2)< len(s1): return False
        counts = [0]*26
        left = 0
        for s in s1:
            counts[ord(s)-ord('a')] += 1
        right = left+len(s1)-1
        i = 0
        while i <= right:
            counts[ord(s2[i])-ord('a')] -= 1
            i += 1
        while right < len(s2):
            if not any(counts): return True
            else:
                counts[ord(s2[left])-ord('a')] += 1
                left += 1
                right += 1
                if right < len(s2): counts[ord(s2[right])-ord('a')] -= 1
        return False
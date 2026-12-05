class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==1:return len(s)
        max_count = 0
        check = set()
        for i in range(len(s)):
            count = 0
            check.clear()
            for j in range(i,len(s)):
                if s[j] not in check:
                    check.add(s[j])
                    count+=1
                    max_count = max(max_count,count)
                else:
                    break
        return max_count
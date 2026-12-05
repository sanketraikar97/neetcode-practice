class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        check = set()
        left=0
        max_len = 0
        for right in range(len(s)):
            while left<=right and s[right] in check:
                check.remove(s[left])
                left+=1
            check.add(s[right])
            max_len = max(max_len,len(check))
        return max_len
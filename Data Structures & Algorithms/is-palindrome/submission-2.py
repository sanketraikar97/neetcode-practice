class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        s1 = s.lower()
        start = 0
        end = len(s)-1
        while start < end:
            if not s1[start].isalnum():
                start += 1
                continue
            if not s1[end].isalnum():
                end -= 1
                continue
            if s1[start] != s1[end]:
                return False
            start+=1
            end-=1
        return True
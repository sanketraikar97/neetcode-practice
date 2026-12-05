class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_low = s.lower()
        s_new = ''.join([char for char in s_low if char.isalnum()])
        s_new = s_new.replace(" ","")
        l = len(s_new)
        for i in range(0,l):
            if i < l//2:
                if s_new[i] != s_new[l-i-1]:
                    return False
        return True
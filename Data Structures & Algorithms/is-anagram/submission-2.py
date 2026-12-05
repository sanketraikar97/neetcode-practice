class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = {}
        t1 = {}
        for char in s:
            if char not in s1.keys():
                s1[char]=1
            else:
                s1[char]+=1
        for char in t:
            if char not in t1.keys():
                t1[char]=1
            else:
                t1[char]+=1
        if s1 == t1:
            return True
        else:
            return False
class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for string in strs:
            s = s+str(len(string))+'|'+string
        return s

    def decode(self, s: str) -> List[str]:
        res = []
        while len(s)>0:
            index = s.find('|')
            start = index+1
            end = int(s[:index])
            s = s[start:]
            # if end == len(s[start:]):
            if end == len(s):
                res.append(s)
                s=''
            else:
                res.append(s[:end])
                s = s[end:]
        return res
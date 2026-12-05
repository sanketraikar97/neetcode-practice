class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for word in strs:
            l = str(len(word))
            res += ''.join([l,'#',word])
        return res

    def decode(self, s: str) -> List[str]:
        l = len(s)
        res = []
        i=0
        while i<l:
            end = s.find('#',i)
            count = int(s[i:end])
            if count == 0:
                res.append('')
            else:
                res.append(s[end+1:end+count+1])
            i = count+end+1
        return res
class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 != 0: return False
        paran = {'{':'}','[':']','(':')'}
        stack =[]
        for char in s:
            if char in paran.keys(): stack.append(char)
            else:
                if not stack: return False
                prev_char = stack.pop()
                if paran[prev_char] != char: return False
                # else: return False
        return True if not stack else False
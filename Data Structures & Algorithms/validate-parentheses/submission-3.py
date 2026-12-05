class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        co = {')':'(', '}':'{',']':'['}
        for ch in s:
            if ch not in co.keys():
                stack.append(ch)
            else:
                if not stack:
                    return False
                top = stack[-1]
                if top == co[ch]:
                    stack.pop()
                else: return False
        if not stack:
            return True
        else:
            return False
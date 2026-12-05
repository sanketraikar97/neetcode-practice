class Solution:
    def isValid(self, s: str) -> bool:
        close_dict = { ')':'(',
                       ']':'[',
                       '}':'{' }
        stack=[]
        for char in s:
            if char in close_dict:
                if stack and close_dict[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return stack == []
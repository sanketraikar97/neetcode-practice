class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ('+','-','*','/')

        for token in tokens:
            if token in operands:
                right = stack.pop()
                left = stack.pop()
                if token == '+':
                    res = left + right
                    stack.append(res)
                elif token == '-':
                    res = left - right
                    stack.append(res)
                elif token == '*':
                    res = left * right
                    stack.append(res)
                else:
                    res = int(left / right)
                    stack.append(res)
            else: stack.append(int(token))
        
        return stack.pop()
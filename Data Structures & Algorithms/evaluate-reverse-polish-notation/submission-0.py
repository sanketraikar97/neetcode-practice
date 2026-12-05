class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        import operator
        operator_dict = { '+' : operator.add,
                          '-' : operator.sub,
                          '*' : operator.mul,
                          '/' : operator.truediv }
        stack = []
        res = 0
        for val in tokens:
            if val not in operator_dict:
                stack.append(int(val))
            else:
                op2 = stack.pop()
                op1 = stack.pop()
                res = int(operator_dict[val](op1,op2))
                stack.append(res)
        return stack[-1]
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack,res = [],[0]*len(temperatures)
        for i in range(len(temperatures)):
            if not stack: stack.append(i)
            else:
                while stack and temperatures[stack[-1]] < temperatures[i]:
                    top = stack[-1]
                    res[top] = i-top
                    stack.pop()
                stack.append(i)
        return res
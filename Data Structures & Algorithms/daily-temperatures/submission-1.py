class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack,res = [],[0]*len(temperatures)
        for i in range(len(temperatures)):
            if not stack: stack.append(i)
            else:
                while stack:
                    top = stack[-1]
                    if temperatures[top] < temperatures[i]:
                        res[top] = i-top
                        stack.pop()
                    else:
                        stack.append(i)
                        break
                if not stack: stack.append(i)
        return res
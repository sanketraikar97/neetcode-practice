class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        x = len(temperatures)
        i = x-1
        res =[]
        stack = []
        while i >= 0:
            count = len(stack)
            if count == 0:
                res.append(-1)
            elif count > 0 and temperatures[stack[count-1]] > temperatures[i]:
                res.append(stack[count-1])
            else:
                while count > 0 and temperatures[stack[count-1]] <= temperatures[i]:
                    stack.pop()
                    count -= 1
                if count == 0:
                    res.append(-1)
                elif count > 0 and temperatures[stack[count-1]] > temperatures[i]:
                    res.append(stack[count-1])
            stack.append(i)
            i -= 1
        
        for j in range(x):
            res[x-j-1] -= j
            if res[x-j-1] < 0:
                res[x-j-1] = 0
        return res[::-1]
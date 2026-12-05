class MinStack:

    def __init__(self):
        self.stack = []
        self.minval = None

    def push(self, val: int) -> None:
        # self.stack.append(val)
        count = len(self.stack)
        if count == 0:
            self.minval = val
            self.stack.append(val)
        elif self.minval >= val:
            self.stack.append((2*val)-self.minval)
            self.minval = val
        elif self.minval < val:
            self.stack.append(val)

    def pop(self) -> None:
        if not self.stack:
            return -1
        if self.stack[-1] < self.minval:
            self.minval = (2*self.minval)-self.stack[-1]
        self.stack.pop()

    def top(self) -> int:
        if self.stack[-1] < self.minval:
            return self.minval
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minval
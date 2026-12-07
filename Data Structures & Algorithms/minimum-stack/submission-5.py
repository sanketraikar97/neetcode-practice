class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = float('inf')
        self.min_track = []

    def push(self, val: int) -> None:
        self.minimum = min(self.minimum,val)
        if not self.min_track: self.min_track.append(self.minimum) 
        elif not val > self.min_track[-1]: self.min_track.append(self.minimum)
        self.stack.append(val)

    def pop(self) -> None:
        if self.stack[-1] == self.minimum:
            del self.min_track[-1:]
            self.minimum = self.min_track[-1] if self.min_track else float('inf')
        del self.stack[-1:]

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minimum

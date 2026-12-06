class MinStack:

    def __init__(self):
        self.s = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.s.append(val)
        if self.minStack:
            val = min(val, self.minStack[-1])
        else:
            val = val
        self.minStack.append(val)

    def pop(self) -> None:
        self.s.pop()
        self.minStack.pop()

    def top(self) -> int:
        a = self.s.pop()
        self.s.append(a)
        return a

    def getMin(self) -> int:
        
        return self.minStack[-1]
        

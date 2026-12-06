class MinStack:

    def __init__(self):
        self.minStack = []


    def push(self, val: int) -> None:
        self.minStack.append(val)

    def pop(self) -> None:
        a = self.minStack.pop()
        return a

    def top(self) -> int:
        a = self.minStack.pop()
        self.minStack.append(a)
        return a

    def getMin(self) -> int:
        return min(self.minStack)
        

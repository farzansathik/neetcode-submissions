class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for i in range(len(operations)):
            if operations[i] == "+":
                a = int(stack[len(stack)-1]) + int(stack[len(stack)-2])
                stack.append(a)
            elif operations[i] == "D":
                b = int(stack[len(stack)-1]) * 2
                stack.append(b)
            elif operations[i] == "C":
                stack.pop()
            else:
                stack.append(int(operations[i]))
        return sum(stack)

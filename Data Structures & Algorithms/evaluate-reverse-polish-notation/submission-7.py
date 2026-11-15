class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for i in tokens:
            if i == "+":
                temp1 = stack.pop() 
                temp2 = stack.pop()
                res = int(temp2) + int(temp1)
                stack.append(res)
            elif i == "-": 
                temp1 = stack.pop() 
                temp2 = stack.pop()
                res = int(temp2) - int(temp1)
                stack.append(res)
            elif i == "*":
                temp1 = stack.pop() 
                temp2 = stack.pop()
                res = int(temp2) * int(temp1)
                stack.append(res)
            elif i == "/":
                temp1 = stack.pop() 
                temp2 = stack.pop()
                res = int(temp2) / int(temp1)
                stack.append(res)
            else:
                stack.append(i)
        return int(stack[0])
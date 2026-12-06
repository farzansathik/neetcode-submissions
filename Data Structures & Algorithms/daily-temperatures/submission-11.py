class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackI = stack.pop()
                temp[stackI] = i - stackI
            stack.append([t, i])
        return temp

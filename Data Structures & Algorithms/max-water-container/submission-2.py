class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        for i in range(len(heights)):
            c = 1
            for e in range(i + 1, len(heights), 1):
                y = min(heights[i], heights[e])
                x = c
                temp = y * x
                max_area = max(max_area,temp)
                c += 1
        return max_area
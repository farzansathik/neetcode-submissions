class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        a = 0
        b = len(heights) - 1
        while a < b:
            height = min(heights[a], heights[b])
            area = height * (b - a)
            max_area = max(max_area, area)
            if heights[a] < heights[b]:
                a += 1
            else:
                b -= 1
        return max_area 
            
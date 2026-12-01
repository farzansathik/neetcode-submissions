class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3
        res = []
        for i in nums:
            count[i] += 1
        
        c = 0
        for color, freq in enumerate(count):
            for e in range(freq):
                nums[c] = color
                c += 1
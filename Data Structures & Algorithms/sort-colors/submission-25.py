class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3
        res = []
        for i in nums:
            count[i] += 1
        for color, freq in enumerate(count):
            res.extend([color] * freq)
        for e in range(len(res)):
            nums[e] = res[e]
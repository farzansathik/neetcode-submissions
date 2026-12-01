class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3
        res = []
        for i in nums:
            if i == 0:
                count[0] += 1
            elif i == 1:
                count[1] += 1
            else:
                count[2] += 1
        for color, freq in enumerate(count):
            res.extend([color] * freq)
        for e in range(len(res)):
            nums[e] = res[e]
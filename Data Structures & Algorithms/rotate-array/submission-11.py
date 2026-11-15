class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        res = []
        k = k % len(nums)
        for i in range(len(nums) - k, len(nums), 1):
            res.append(nums[i])
        for e in range(0, len(nums) - k, 1):
            res.append(nums[e])
        
        for o in range(len(res)):
            nums[o] = res[o] 
        
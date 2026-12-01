class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            for e in range(i,len(nums)):
                if nums[i] > nums[e]:
                    temp = nums[i]
                    nums[i] = nums[e]
                    nums[e] = temp
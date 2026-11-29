class Solution:
    def search(self, nums: List[int], target: int) -> int:
        half = len(nums) // 2
        middle = nums[half]
        if target <= middle:
            for i in range(0, half + 1, 1):
                if nums[i] == target:
                    return i
        else:
            for e in range(half,len(nums), 1):
                if nums[e] == target:
                    return e
        return -1
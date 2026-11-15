class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:

        a = 0
        for i in range(len(nums)):
            if nums[i] > target:
                return i
            elif nums[i] == target:
                return i
        return len(nums)

        l = 0
        r = len(nums) - 1

        while l <= r:
            m = l + ((r-l) // 2)

            if m == target:
                return m
            elif m < target:
                r = m - 1
            elif m > target:
                l = m + 1
            elif l < target < r:
                return m + 1
            else:
                return len(nums)



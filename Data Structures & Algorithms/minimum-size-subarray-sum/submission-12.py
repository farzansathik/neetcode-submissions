class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        total = 0
        res = 9999999999

        for r in range(len(nums)):
            total += nums[r]
            while total >= target:
                size = r - l + 1
                res = min(size, res)
                total -= nums[l]
                l += 1

        if res == 9999999999:
            return 0
        else:
            return res

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        res = []

        for i in nums:
            if i not in res:
                res.append(i)

        for e in range(len(res)):
            nums[e] = res[e]

        nums = nums[:len(res)]
        return len(nums)

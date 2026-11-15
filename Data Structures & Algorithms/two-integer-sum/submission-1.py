class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        for i in range(len(nums)):
            h[nums[i]] = i
        for e in range(len(nums)):
            y = target - nums[e]
     
            if y in h and h[y] != e:
                return [e, h[y]]
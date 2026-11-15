class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res_map = {}
        
        for e,i in enumerate(nums):
            diff = target - i
            if i in res_map:
                return [res_map[i],e]
            res_map[diff] = e
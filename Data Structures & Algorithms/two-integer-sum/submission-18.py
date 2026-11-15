class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i, e in enumerate(nums):
            diff = target - e
            if diff in map:
                return [map[diff], i]
            else:
                map[e] = i    
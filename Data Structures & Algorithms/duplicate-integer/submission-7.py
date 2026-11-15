class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = []
        for i in nums:
            if i not in a:
                a.append(i)
        if len(nums) != len(a):
            return True 
        return False


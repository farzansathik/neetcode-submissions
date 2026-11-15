class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = []
        for i in nums:
            if i not in a:
                a.append(i)

        if len(a) != len(nums):
            return True
        else:
            return False
        

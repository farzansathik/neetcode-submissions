class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = []
        c = 0
        for i in nums:
            if i not in a:
                a.append(i)
                c += 1
        if c != len(nums):
            return True
        else:
            return False
        

            
         
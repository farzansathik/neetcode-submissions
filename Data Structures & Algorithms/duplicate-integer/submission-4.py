class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = set()
        for i in nums:
            if i in x:
                return True
                break
            else:
                x.add(i)
        else:
            return False
        

            
         
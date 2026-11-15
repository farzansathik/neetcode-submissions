class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h=[]
        x=0
        while x < len(nums):
            for j in range(x+1,len(nums)):
                if (nums[x]+nums[j])==target:
                    h.append(x)
                    h.append(j)
                    break
            x=x+1
        return h
                   
    
    
        
    
    
    




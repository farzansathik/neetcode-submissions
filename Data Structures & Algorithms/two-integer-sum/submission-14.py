class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
            x = {}
            for i in range(len(nums)):
                x[nums[i]] = i
            for i in range(len(nums)):    
                    y = target - nums[i]
                    if y in x and x[y] != i:
                        return [i,x[y]]
        

    
                   
    
    
        
    
    
    




        

    
                   
    
    
        
    
    
    




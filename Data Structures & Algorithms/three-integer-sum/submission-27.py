class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i, e in enumerate(nums):
            target = -e
            l = i + 1
            r = len(nums) - 1
            if i > 0 and e == nums[i - 1]:
                continue

            while l < r:
                if (nums[l] + nums[r]) == target:
                    res.append([e, nums[l], nums[r]]) 
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1  
                elif (nums[l] + nums[r]) > target:
                        r -= 1
                elif (nums[l] + nums[r]) < target:
                        l += 1
        return res
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a = len(nums)
        m = a // 2

        if nums[m] > target:
            for i in range(m):
                if nums[i] == target:
                    return i    
        else:
            for e in range(m,len(nums)):
                if nums[e] == target:
                    return e
        return -1
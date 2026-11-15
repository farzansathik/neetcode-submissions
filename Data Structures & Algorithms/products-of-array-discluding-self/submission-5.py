import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums2 = []
        res = []
        c = 0
        for e in nums:
            nums2.append(e)
        for i in nums:
            nums2.remove(i)
            temp = math.prod(nums2)
            res.append(temp)
            nums2.insert(c,i)
            c += 1
        return res
            
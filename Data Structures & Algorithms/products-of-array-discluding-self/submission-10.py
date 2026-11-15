import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = [1] * len(nums)
        res = []
        for i in range(len(nums)):
            if i == 0:
                prefix.append(nums[i])
            else:
                prefix.append(prefix[i-1] * nums[i])
        # print(prefix)
        for e in range(len(nums)-1,-1,-1):
            if e == len(nums)-1:
                postfix[e] = nums[e]
            else:
                postfix[e] = postfix[e+1] * nums[e]
        # print(postfix)
        for j in range(len(nums)):
            if j == 0:
                res.append(postfix[j+1])
            elif j == len(nums) - 1:
                res.append(prefix[j-1])
            else:
                res.append(prefix[j-1] * postfix[j+1])
        return res
            
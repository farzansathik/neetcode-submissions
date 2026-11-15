import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        post = [1] * len(nums)
        prefix = 1
        postfix = 1
        res = []
        for i in range(len(nums)):
            pre[i] = prefix
            prefix *= nums[i]
        for e in range(len(nums) - 1, -1, -1):
            post[e] = postfix
            postfix *= nums[e]
        # print(pre)
        # print(post)
        for a, b in zip(pre,post):
            c = a*b
            res.append(c)
        return res

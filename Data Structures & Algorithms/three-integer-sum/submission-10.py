class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        res = []

        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            a = i + 1
            b = n - 1
            target = -nums[i]

            while a < b:
                if nums[a] + nums[b] == target:
                    temp = [nums[i], nums[a], nums[b]]
                    res.append(temp)

                    a += 1
                    b -= 1 

                    while a  < b and nums[a] == nums[a - 1]:
                        a += 1
                    while a < b and nums[b] == nums[b + 1]:
                        b -= 1
                elif nums[a] + nums[b] < target:
                    a += 1
                elif nums[a] + nums[b] > target:
                    b -= 1
        return res 
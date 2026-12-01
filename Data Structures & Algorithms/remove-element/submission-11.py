class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        res = []

        for i in nums:
            if i != val:
                res.append(i)
        for e in range(len(res)):
            nums[e] = res[e]
        return len(res)
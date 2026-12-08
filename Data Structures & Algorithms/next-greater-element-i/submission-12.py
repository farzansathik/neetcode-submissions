class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = [-1] * len(nums1)
        
        map = {}
        for a, b in enumerate(nums1):
            map[b] = a
        
        stack = []

        for i in range(len(nums2)):
            curr = nums2[i]
            while stack and curr > stack[-1]:
                val = stack.pop()
                ind = map[val]
                res[ind] = curr
            if curr in map:
                stack.append(curr)
        return res

        
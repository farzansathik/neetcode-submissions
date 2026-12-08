class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        map = {}
        for a, b in enumerate(nums2):
            map[b] = a
        
        res = [-1] * len(nums1)
        for i in range(len(nums1)):
            ind = map[nums1[i]]
            for e in range(ind + 1, len(nums2)):
                if nums2[e] > nums1[i]:
                    m = nums2[e]
                    res[i] = m
                    break
        return res

        
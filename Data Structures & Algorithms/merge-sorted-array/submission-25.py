class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        res = []
        l = 0
        r = 0
        while l < m and r < n:
            if nums1[l] < nums2[r]:
                res.append(nums1[l])
                l += 1
            else:
                res.append(nums2[r])
                r += 1
        
        if l < m:
            for i in nums1[l:]:
                res.append(i)

        if r < n:
            for e in nums2[r:]:
                res.append(e)
        
        for u in range(m + n):
            nums1[u] = res[u]


                                   
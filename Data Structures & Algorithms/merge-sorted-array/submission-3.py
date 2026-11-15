class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums3 = nums1[:m] + nums2[:n]
        nums3 = sorted(nums3)
        for i in range(len(nums3)):
            nums1[i] = nums3[i]
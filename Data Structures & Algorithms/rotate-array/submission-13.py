class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)
        def reverse(a, b, nums_list):
            while a < b:
                nums_list[a], nums_list[b] = nums_list[b], nums_list[a]
                a += 1
                b -= 1
        reverse(0, len(nums) - 1, nums)
        reverse(0, k - 1, nums)
        reverse(k, len(nums) - 1, nums)
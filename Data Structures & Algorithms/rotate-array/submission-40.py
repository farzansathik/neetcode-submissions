class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)

        def reverse(l, r):
            while l <= r:
                temp_l = nums[l]
                temp_r = nums[r]
                nums[l] = temp_r
                nums[r] = temp_l
                
                l += 1
                r -= 1
            return nums
             
        a = reverse(0, len(nums) - 1)
        b = reverse(0, k - 1)
        c = reverse(k, len(nums) - 1)




     
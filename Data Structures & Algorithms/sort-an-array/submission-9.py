class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def mergeSort(nums):
            if len(nums) <= 1:
                return nums

            mid = len(nums) // 2
            left_half = mergeSort(nums[:mid])
            right_half = mergeSort(nums[mid:])

            return merge(left_half, right_half)
        
        def merge(left,right):
            sorted_array = []
            i = 0
            j = 0

            while i < len(left) and j < len(right):
                if left[i] < right[j]:
                    sorted_array.append(left[i])
                    i += 1
                else:
                    sorted_array.append(right[j])
                    j += 1
                
            while i < len(left):
                sorted_array.append(left[i])
                i += 1
            while j < len(right):
                sorted_array.append(right[j])
                j += 1
            return sorted_array
        return mergeSort(nums)
 
                
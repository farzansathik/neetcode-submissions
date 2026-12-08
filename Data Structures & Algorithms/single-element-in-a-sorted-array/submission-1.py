class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        freqMap = Counter(nums)
        for key, val in freqMap.items():
            if val == 1:
                return key

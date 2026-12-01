class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        maj = len(nums) // 2

        map = defaultdict(int)

        for i in nums:
                map[i] += 1

        for num, count in map.items():
            if count > maj:
                return num
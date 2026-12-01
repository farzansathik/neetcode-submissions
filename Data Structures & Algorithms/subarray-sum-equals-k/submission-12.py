class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1

        curr_sum = 0
        res = 0

        for i in nums:
            curr_sum += i
            res += prefix_count[curr_sum - k]
            prefix_count[curr_sum] += 1
        
        return res

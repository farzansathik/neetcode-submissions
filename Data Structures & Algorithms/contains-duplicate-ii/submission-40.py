class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        res = set()         

        a = 0

        for b in range(len(nums)):
            if abs(a - b) > k:
                res.remove(nums[a])
                a += 1
            if nums[b] in res:
                return True
            res.add(nums[b])
        return False


                
                

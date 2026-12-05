class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        
        l = 0
        r = x
        while l <= r:
            mid = (l + r) // 2
            a = mid * mid      
            if a == x:
                return mid
            elif a < x:
                l = mid + 1
            else:
                r = mid - 1
        if a < x:
            return mid
        else:
            return mid - 1


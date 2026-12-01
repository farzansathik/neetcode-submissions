class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(st: str):
            l = 0
            r = len(st) - 1
            if len(st) == 1:
                return True
            if len(st) < 1:
                return False
            
            while l <= r:
                if st[l] != st[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        if isPalindrome(s):
            return True
        for e in range(len(s)):
            temp = s[:e] + s[e + 1:]
            if isPalindrome(temp):
                return True
        return False
                


                
                
        
             
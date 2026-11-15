class Solution:
    def isPalindrome(self, s: str) -> bool:
            a = 0
            b = len(s) - 1

            while a < b:
                if s[a] != s[b]:
                    return False
                a += 1
                b -= 1
            return True
    def validPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum())
        a = 0 
        b = len(s) - 1

        while a < b:
            if s[a] != s[b]:
                conA = s[a+1:b+1]
                conB = s[a:b]
                # return (isPalindrome(conA) or isPalindrome(conB))
                return self.isPalindrome(conA) or self.isPalindrome(conB)
            a += 1
            b -= 1
        return True 
                
        
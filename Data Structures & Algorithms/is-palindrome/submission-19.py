class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        l = 0

        cl = ""
        for char in s:
            if char.isalnum():
                cl += char
        print(cl)
        r = len(cl) - 1
        while l < r:
            if cl[l] == cl[r]:
                l += 1
                r -= 1
            else:
                return False
        return True
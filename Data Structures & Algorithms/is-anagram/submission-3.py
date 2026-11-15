class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x = sorted(s)
        y = sorted(t)

        if x[0:len(x)] == y[0:len(y)]:
            return True
        else:
            return False
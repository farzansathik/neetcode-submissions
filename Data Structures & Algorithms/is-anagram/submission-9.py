class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x, y = {}, {}

        for i in s:
            x[i] = 1 + x.get(i,0)
        for i in t:
            y[i] = 1 + y.get(i,0)

        if x == y:
            return True
        else:
            return False
    
        
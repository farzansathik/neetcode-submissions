class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1 = sorted(s1) 
        for i in range(len(s2)):
            if s2[i]  in s1:
                temp = s2[i:len(s1) + i]
                temp = sorted(temp)
                if temp == s1:
                    return True
        return False 
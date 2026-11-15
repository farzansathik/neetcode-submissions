class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i))
            res += "#"
            res += i
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        a = 0

        while a < len(s):
            b = a
            while s[b] != "#":
                b += 1
            length = int(s[a:b])
            temp = s[b + 1: b + 1 + length]
            res.append(temp)
            a = b + 1 + length
        return res    

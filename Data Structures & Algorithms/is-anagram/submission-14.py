class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        map = defaultdict(int)
        map2 = defaultdict(int)

        for i, e in enumerate(s):
            map[e] += 1
        for a, b in enumerate(t):
            map2[b] += 1
        for n in s:
            if map[n] != map2[n]:
                return False
        return True
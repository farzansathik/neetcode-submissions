class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_map = defaultdict(int)
        s2_map = defaultdict(int)

        for i in s1:
            s1_map[i] += 1
        
        a = 0
        for b in range(len(s2)):
            s2_map[s2[b]] += 1

            while (b - a + 1) > len(s1):
                s2_map[s2[a]] -= 1
                if s2_map[s2[a]] == 0:
                    del s2_map[s2[a]]
                a += 1
            if s2_map == s1_map:
                return True
        return False
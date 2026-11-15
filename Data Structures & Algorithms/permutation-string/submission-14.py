class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        h1 = defaultdict(int)
        h2 = defaultdict(int)

        for i in range(len(s1)):
            h1[s1[i]] += 1
            h2[s2[i]] += 1

        if h1 == h2:
            return True

        for r in range(len(s1), len(s2)):
            right_char = s2[r]
            h2[right_char] += 1

            left_char = s2[r - len(s1)]
            h2[left_char] -= 1

            if h2[left_char] == 0:
                del h2[left_char]
            
            if h1 == h2:
                return True
        return False
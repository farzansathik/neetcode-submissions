class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        num = 0
        a = 0
        b = len(people) - 1

        while a <= b:
            temp = people[a] + people[b]
            num += 1
            if temp <= limit: 
                a += 1
                b -= 1 
            elif temp > limit:
                b -= 1
        return num
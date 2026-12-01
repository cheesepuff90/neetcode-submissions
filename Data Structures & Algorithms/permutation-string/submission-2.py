class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Counter = Counter(s1)
        s2Counter = Counter(s2[:len(s1)])

        if s1Counter == s2Counter:
            return True

        l = 0

        for r in range(len(s1), len(s2)):
            s2Counter[s2[r]] += 1
            s2Counter[s2[l]] -= 1

            if s2Counter[s2[l]] == 0:
                del s2Counter[s2[l]]
            
            if s1Counter == s2Counter:
                return True
            
            l += 1

        return False
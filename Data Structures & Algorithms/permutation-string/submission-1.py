class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dicts1 = Counter(s1)
        
        for l in range(len(s2)):
            if s2[l] in dicts1 and l + len(s1) <= len(s2):
                if dicts1 == Counter(s2[l: l + len(s1)]):
                    return True

                    
        
        return False
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        seta = {}
        for c in s1:
            seta[c] = seta.get(c, 0) + 1
            
        setlen = len(s1)

        for i, s in enumerate(s2):
            if i + setlen > len(s2):
                break

            copy = seta.copy()
            if s not in copy:
                continue
            
            setb = s2[i:i+setlen]
            flag = True

            for element in setb:
                if element in copy and copy[element] > 0:
                    copy[element] -= 1
                else:
                    flag = False
                    break

            if flag:
                return True

        
        return False
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        wordset = {}

        for i, c in enumerate(s1):
            wordset[c] = wordset.get(c, 0) + 1

        wordlen = len(s1)

        for i in range(len(s2) - wordlen + 1):
            setcopy = wordset.copy()

            if s2[i] not in setcopy:
                continue
            
            tempword = s2[i:i+wordlen]
            flag = False

            for word in tempword:
                if word in setcopy and setcopy[word] > 0:
                    setcopy[word] -= 1
                    flag = True
                else:
                    flag = False
                    break
            
            if flag:
                return flag
        
        return False

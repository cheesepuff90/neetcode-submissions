class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hm = {i: [] for i in range(numCourses)}

        for c, p in prerequisites:
            hm[c].append(p)

        visit = set()

        def dfs(c):
            if c in visit:
                return False
            
            if hm[c] == []:
                return True

            visit.add(c)
            for p in hm[c]:
                if not dfs(p):
                    return False
            visit.remove(c)
            hm[c] = []
            return True        


        
        for p in prerequisites:
            if not dfs(p[0]):
                return False
        
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        sub = defaultdict(list)

        for s in strs:
            copy = sorted(s)
            sub["".join(copy)].append(s)

        return list(sub.values())
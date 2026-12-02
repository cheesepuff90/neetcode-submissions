class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strdict = defaultdict(list)

        for s in strs:
            store = [0] * 26

            for c in s:
                idx = ord(c) - ord('a')
                store[idx] += 1
            
            strdict[tuple(store)].append(s)

        return list(strdict.values())
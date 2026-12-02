class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        lst = []

        for key, value in freq.items():
            lst.append((value, key))

        lst.sort(reverse=True)

        ans = []
        
        for i in range(k):
            ans.append(lst[i][1])

        return ans
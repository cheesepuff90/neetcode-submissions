class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequent = {}

        for num in nums:
            frequent[num] = frequent.get(num, 0) + 1
        
        heap = []

        for key, value in frequent.items():
            heapq.heappush(heap, (value, key))

        while len(heap) > k:
            heapq.heappop(heap)

        ans = []

        while heap:
            v, k = heapq.heappop(heap)
            ans.append(k)
        
        return ans
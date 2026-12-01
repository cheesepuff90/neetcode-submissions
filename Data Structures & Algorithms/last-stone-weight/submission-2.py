class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            s1 = heapq.heappop(heap)
            s2 = heapq.heappop(heap)

            if s1 == s2:
                continue
            else:
                heapq.heappush(heap, min(s1, s2) - max(s1, s2))
        

        return -1 * heap[0] if heap else 0
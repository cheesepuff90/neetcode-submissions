class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        ans = []

        for point in points:
            heapq.heappush(heap, (self.distance(point, [0, 0]), point))

        curMin = heap[0][0]
        c = 1
        while c <= k:
            cur = heapq.heappop(heap)
            ans.append(cur[1])
            c += 1
        
        return ans

    
    def distance(self, p1, p2):
        d1 = (p1[0] - p2[0]) ** 2
        d2 = (p1[1] - p2[1]) ** 2
        return math.sqrt(d1 + d2)
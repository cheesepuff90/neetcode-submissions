class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        
        self.heap = []

        for num in nums:
            heapq.heappush(self.heap, -num)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, -val)
        
        temp = []

        v = self.k
        ans = float('inf')

        for i in range(v):
            cur = heapq.heappop(self.heap)
            temp.append(cur)
            ans = cur
        
        for num in temp:
            heapq.heappush(self.heap, num)

        return -ans
        
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = lambda x: x[0] ** 2 + x[1] ** 2

        def partition(l, r):
            pivot = r
            ptr = l
            pDist = distance(points[pivot])

            for i in range(l, r):
                if distance(points[i]) <= pDist:
                    points[i], points[ptr] = points[ptr], points[i]
                    ptr += 1
            
            points[pivot], points[ptr] = points[ptr], points[pivot]
            return ptr

        l, r = 0, len(points) - 1
        pivot = len(points)

        while pivot != k:
            pivot = partition(l, r)

            if pivot > k:
                l = pivot - 1
            else:
                r = pivot + 1
        
        return points[:k]
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        pq = []
        for p in points:
            d = math.dist([p[0], p[1]], [0, 0])
            heapq.heappush(pq, (d, [p[0], p[1]]))
        res = []
        while k:
            res.append(heapq.heappop(pq)[1])
            k -= 1
        return res

            

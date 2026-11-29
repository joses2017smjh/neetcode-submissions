class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        point = []
        res = []
        for x , y in points:
            dist = math.sqrt(x*x + y*y)
            point.append([dist, x, y])
        heapq.heapify(point)
        while k > 0:
            dist, x, y = heapq.heappop(point)
            res.append([x, y])
            k -= 1
        return res


        
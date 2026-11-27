class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        res = []

        for point in points:
            x = point[0]
            y = point[1]
            dis = (x**2) + (y**2)
            min_heap.append([dis, x, y])

        heapq.heapify(min_heap)

        while k > 0:
            dis, x, y = heapq.heappop(min_heap)
            res.append([x, y])
            k = k - 1

        return res

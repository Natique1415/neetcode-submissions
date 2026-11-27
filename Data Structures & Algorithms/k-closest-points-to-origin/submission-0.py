"""
The distance between two points is defined as the Euclidean distance (sqrt((x1 - x2)^2 + (y1 - y2)^2))

one point is fixed => origin ( 0,0 )

x2 = 0
y2 = 0

sqrt(  (x1)^2 + (y1)^2)  )

sorted in ascending order based on the d/s from the origin

"""

import math


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        res = []
        for point in points:
            x = point[0]
            y = point[1]
            dis = math.sqrt(x**2 + y**2)
            heapq.heappush(min_heap, (dis, [x, y]))

        while k > 0:
            res.append(heapq.heappop(min_heap)[1])
            k = k - 1

        return res

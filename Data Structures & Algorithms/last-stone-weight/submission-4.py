class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            fsw = heapq.heappop_max(stones)
            ssw = heapq.heappop_max(stones)
            diff = abs(fsw - ssw)

            if diff != 0:    
                heapq.heappush_max(stones, diff)

        if (len(stones) == 1):
            return stones[0]
        else:
            return 0
  
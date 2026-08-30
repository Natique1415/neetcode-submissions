class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = nums
        heapq.heapify_max(nums)

    def add(self, val: int) -> int:
        heapq.heappush_max(self.nums, val)

        extras = []
        k = self.k

        while k >= 1:
            extras.append(heapq.heappop_max(self.nums))
            k -= 1

        kthlargest = extras[-1]

        for extra in extras:
            heapq.heappush_max(self.nums, extra)
        return kthlargest

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        heapq.heapify(nums)
        res = []
        #for i in range(0,len(nums)):
        while nums != []:
            res.append(heapq.heappop(nums))

        return res


    def build_min_heap(self, nums: List[int]):
        lastParentIndex = (len(nums) // 2) - 1

        for j in range(lastParentIndex, -1, -1):
            self.min_heapify(nums, j)

    def min_heapify(self, nums: List[int], i: int):
        smallest = i
        leftChild = (2 * i) + 1
        rightChild = (2 * i) + 2

        if leftChild < len(nums) and nums[leftChild] < nums[smallest]:
            smallest = leftChild

        if rightChild < len(nums) and nums[rightChild] < nums[smallest]:
            smallest = rightChild

        if smallest != i:
            nums[smallest], nums[i] = nums[i], nums[smallest]
            self.min_heapify(nums, smallest)

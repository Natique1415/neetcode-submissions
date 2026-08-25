class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]):
        res = []
        for num in nums1:
            i = nums2.index(num)

            if i == (len(nums2) - 1):
                res.append(-1)

            else:
                is_j = False
                for j in range(i + 1, len(nums2)):
                    if nums2[j] > num:
                        res.append(nums2[j])
                        is_j = True
                        break

                if is_j is False:
                    res.append(-1)

        return res

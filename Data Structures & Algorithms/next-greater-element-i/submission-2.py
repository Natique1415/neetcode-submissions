class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hashMap = {}
        res = []

        for num in nums1:
            i = nums2.index(num)
            hashMap[num] = []

            for j in range(i + 1, len(nums2)):
                if nums2[j] > num:
                    hashMap[num].append(nums2[j])

        for num in nums1:
            if hashMap[num] == []:
                res.append(-1)

            else:
                res.append(hashMap[num][0])

        return res

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1idx = {}
        for idx, val in enumerate(nums1):
            nums1idx[val] = idx

        res = [-1] * len(nums1)
        stack = []

        for i in range(len(nums2) - 1, -1, -1):
            curr = nums2[i]

            if stack == []:
                stack.append(curr)

            # stack != []
            else:
                if curr < stack[-1]:
                    if curr in nums1:
                        res[nums1idx[curr]] = stack[-1]
                    stack.append(curr)

                # curr > stack[-1]
                else:
                    while stack and curr > stack[-1]:
                        stack.pop()

                    if curr in nums1:
                        if stack != []:
                            res[nums1idx[curr]] = stack[-1]
                    stack.append(curr)

        return res

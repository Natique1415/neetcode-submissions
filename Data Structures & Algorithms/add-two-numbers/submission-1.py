# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        num1, num2 = "", ""

        curr = l1
        while curr is not None:
            num1 += str(curr.val)
            curr = curr.next

        curr = l2
        while curr is not None:
            num2 += str(curr.val)
            curr = curr.next

        num1 = int(num1[::-1])
        num2 = int(num2[::-1])
        res = (str(num1 + num2))[::-1]

        rh = ListNode(int(res[0]))
        curr = rh

        for t in res[1:]:
            temp = ListNode(int(t))
            curr.next = temp
            curr = temp

        return rh

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        temp = head 
        prev = None 
        next = head.next

        while temp:
            next = temp.next
            temp.next = prev 
            prev = temp 

            temp = next

        head = prev
        return head



        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = cur = ListNode()
        top = list1
        bottom = list2

        while top and bottom:
            if top.val < bottom.val:
                cur.next = top
                top = top.next
            else:
                cur.next = bottom
                bottom = bottom.next
            cur = cur.next

        cur.next = top or bottom

        return dummy.next
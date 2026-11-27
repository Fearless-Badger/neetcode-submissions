# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode(val=-1, next=None)
        top = list1
        bottom = list2
        
        if top and bottom and top.val < bottom.val:
            dummy.next = top
        elif top and bottom:
            dummy.next = bottom
        elif top and not bottom:
            return top
        elif bottom and not top:
            return bottom
        
        cur = ListNode()

        while top and bottom:
            if top.val < bottom.val:
                cur.next = top
                top = top.next
            else:
                cur.next = bottom
                bottom = bottom.next
            cur = cur.next

        if top and bottom is None:
            cur.next = top
        elif bottom and top is None:
            cur.next = bottom

        return dummy.next
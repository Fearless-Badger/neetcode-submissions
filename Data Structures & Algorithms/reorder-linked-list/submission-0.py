# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # slow is pointing at middle
        slow  = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        cur = slow.next
        slow.next = prev = None

        # now, reverse second half

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp


        # prev = head of reversed LL
        #
        # merge LL

        
        while prev:
            temp2 = prev.next
            temp1 = head.next

            head.next = prev
            prev.next = temp1

            prev = temp2
            head = temp1


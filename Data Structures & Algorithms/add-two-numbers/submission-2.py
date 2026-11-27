# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur = dummy = ListNode(-1, None)
        carry = False
        while l1 or l2 or carry:

            cur_sum = (l1.val if l1 else 0) + (l2.val if l2 else 0) + (1 if carry else 0)
            dig = cur_sum % 10
            carry = True if cur_sum > 9 else False

            cur.next = ListNode(dig, None)
            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next
        

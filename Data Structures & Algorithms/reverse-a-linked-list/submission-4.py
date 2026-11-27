# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-1, next=head)

        prev = None
        cur = dummy.next

        while cur and cur.next:
            nxt_node = cur.next
            cur.next = prev
            prev = cur
            cur = nxt_node
            
        if cur:
            cur.next = prev

        return cur



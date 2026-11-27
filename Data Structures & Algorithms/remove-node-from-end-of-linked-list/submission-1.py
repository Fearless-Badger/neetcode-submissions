# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        remove = scan = dummy = ListNode(-1, head)

        for i in range(n):
            scan = scan.next

        while scan.next:
            remove = remove.next
            scan = scan.next

        # Dummy    ->   None
        remove.next = remove.next.next

        return dummy.next
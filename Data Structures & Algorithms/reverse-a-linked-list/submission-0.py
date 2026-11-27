# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        scan = head
        prev_node = None
        while scan:
            temp = scan.next
            scan.next = prev_node
            prev_node = scan
            scan = temp
        return prev_node
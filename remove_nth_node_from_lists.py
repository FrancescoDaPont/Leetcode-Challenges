# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0 , head)

        slow = dummy
        fast = dummy

        # Keep distance of n between the two pointers
        for _ in range (n + 1):
            fast = fast.next

        while fast:
            fast = fast.next
            slow = slow.next

        # This removes a node also on dummy
        slow.next = slow.next.next

        return dummy.next
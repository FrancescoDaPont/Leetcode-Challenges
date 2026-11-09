# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        # If not at least two nodes then no repetition is possible
        if not head or not head.next:
            return head

        # Doable even faster by using just a pointer: head.next and head.next.next
        left: ListNode = head
        right:ListNode = head.next

        while right:
            if (right.val != left.val):
                right = right.next
                left = left.next
            else:
                right = right.next
                left.next = right

        return head
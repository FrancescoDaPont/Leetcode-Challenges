# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0, head)

        if dummy.next and dummy.next.next and k > 0:
            tail = head
            length = 1
            while tail.next:
                tail = tail.next
                length += 1
            # Take modulo to avoid useless iterations
            k = k % length
            
            # For k times
            for _ in range(k):
                left = dummy.next
                right = dummy.next.next
                # Go through the whole list
                while right.next:
                    right = right.next
                    left = left.next

                # Truncate list on left
                left.next = None
                # Make right the first node
                right.next = dummy.next
                dummy.next = right

        return dummy.next
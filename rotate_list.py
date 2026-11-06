# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next or k == 0:
            return head
        
        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1
        # Take modulo to avoid useless iterations
        k = k % length

        # Make it a circular list
        tail.next = head

        dist_from_tail = length - k
        new_tail = head
        for _ in range(dist_from_tail - 1):
            new_tail = new_tail.next

        # Break the circle and get new head
        new_head = new_tail.next
        new_tail.next = None

        return new_head
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0 , head)

        left = dummy # H

        while left.next and left.next.next:
            first = left.next # 1
            second = left.next.next # 2

            first.next = second.next # first.next <- 3
            second.next = first # second.next <- 1
            left.next = second # left.next <- 2

            left = first # left <- 1

        return dummy.next
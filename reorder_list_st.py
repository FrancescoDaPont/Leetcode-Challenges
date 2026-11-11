# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        nodes_stack = []
        slow, fast = head, head
        list_len = 0

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            list_len += 1

        while slow:
            nodes_stack.append(slow)
            slow = slow.next
            list_len += 1

        curr = head
        for _ in range(list_len // 2):
            tail:ListNode = nodes_stack.pop()

            next_node = curr.next
            curr.next = tail
            tail.next = next_node

            curr = next_node

        curr.next = None
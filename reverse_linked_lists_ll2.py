# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(
        self, head: ListNode | None, left: int, right: int
    ) -> ListNode | None:

        rev_list = []

        if not head or left == right:
            return head

        curr = head
        pos = 1
        rev_stack = []
        while curr:
            if left <= pos <= right:
                rev_stack.append(curr.val)
                if pos == right:
                    while rev_stack:
                        rev_list.append(rev_stack.pop())
            else:
                rev_list.append(curr.val)

            pos += 1
            curr = curr.next

        dummy = ListNode(0)
        tail = dummy

        for val in rev_list:
            tail.next = ListNode(val)
            tail = tail.next

        return dummy.next


# In place solution:
"""class Solution:
    def reverseBetween(
        self, head: ListNode | None, left: int, right: int
    ) -> ListNode | None:
        if not head or left == right:
            return head

        dummy = ListNode(0, head)
        prev = dummy

        # 1. Move `prev` to the node right BEFORE position `left`
        for _ in range(left - 1):
            prev = prev.next

        # `curr` is the first node of the sublist to be reversed.
        # It will stay pointing to this exact node and slowly move rightward as nodes are plucked after it.
        curr = prev.next

        # 2. Reverse `right - left` links by repeatedly moving `curr.next` right after `prev`
        for _ in range(right - left):
            temp = curr.next          # Node to pluck and move to the front of the sublist
            curr.next = temp.next     # Detach `temp` from after `curr`
            temp.next = prev.next     # Point `temp` to the current front of the reversed sublist
            prev.next = temp          # Make `temp` the new front right after `prev`

        return dummy.next"""

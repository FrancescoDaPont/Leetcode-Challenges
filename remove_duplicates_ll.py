# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)

        # If not at least two nodes then no repetition is possible
        if not head or not head.next:
            return head

        left = dummy
        center:ListNode = head
        right:ListNode = head.next

        while right:
            equal_val = -1
            if (center.val != right.val):
                # Advance center and left only if center and right are different
                left = left.next
                center = center.next
                right = right.next
            # Case center and right are equal
            else:
                equal_val = center.val
                # Advance right until it meets a value different than the last equal_val
                while right and right.val == equal_val:
                    right = right.next
                    left.next = right
                    center = right
                if right:
                    right = right.next
        
        return dummy.next
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next: ListNode | None = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        head1 = list1
        head2 = list2

        # Create merged linked list
        merged = ListNode()
        # Keep track of last merged list node
        curr_merged = merged

        curr1 = head1   
        curr2 = head2

        while curr1 and curr2:
            print(curr1.val)
            print(curr2.val)
            if curr1.val <= curr2.val:
                curr_merged.next = curr1
                curr1 = curr1.next
            else:
                curr_merged.next = curr2
                curr2 = curr2.next

            # Progress with list    
            curr_merged = curr_merged.next

        if curr1:
            curr_merged.next = curr1
        else:
            curr_merged.next = curr2            

        return merged.next
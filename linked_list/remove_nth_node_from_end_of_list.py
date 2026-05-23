# Create 2 pointers left and right
# Create the difference between left and right pointer of the size n
# Now move both left and right pointer until right pointer reaches end
# Now left pointer will be just before the node which needs to be deleted.

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        if not head or not head.next:
            return None
        
        dummy = ListNode(-1)
        dummy.next = head

        left, right = dummy, dummy
        distance = 0

        while distance < n:
            right = right.next # type: ignore
            distance += 1

        print(right.val) # type: ignore

        while right.next: # type: ignore
            left = left.next # type: ignore
            right = right.next # type: ignore
        
        left.next = left.next.next # type: ignore

        return dummy.next
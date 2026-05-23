# Use fast and slow pointer
# fast starts at head.next and moves at the pace of 2 nodes
# slow starts at head and moves at the pace of 1 node
# When both fast and slow pointer meets, it is because of cycle.

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head:
            return False

        slow, fast = head, head.next

        while fast and fast.next:
            if slow == fast:
                return True

            slow = slow.next # type: ignore
            fast = fast.next.next
        
        return False
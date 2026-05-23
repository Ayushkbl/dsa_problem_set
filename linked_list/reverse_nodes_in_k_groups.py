# Use Stack
# Create stack which stores nodes, until the size of stack = k
# When size of stack reaches k, pop from stack and append each node in the new list
# When stack size does not reach k, do not reverse.

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        dummy = ListNode()
        cur = head
        new_list = dummy
        stack = []

        while cur:
            stack.append(cur)
            
            if len(stack) == k:
                cur = cur.next
                while stack:
                    node = stack.pop()
                    new_list.next = node
                    new_list = node
                new_list.next = cur
            else:
                cur = cur.next
        
        return dummy.next
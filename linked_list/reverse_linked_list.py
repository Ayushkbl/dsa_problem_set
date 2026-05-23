# Use two nodes prev_node and next_node, prev_node starts None, next_node starts head
# Store next_node.next in tmp and update next_node.next to prev_node
# Update prev_node as next_node and next_node as tmp
# Repeat the above steps until next_node != None

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None or head.next is None:
            return head
        
        prev_node = None
        next_node = head

        while next_node != None:
            tmp_node = next_node.next
            next_node.next = prev_node
            prev_node = next_node
            next_node = tmp_node
        
        return prev_node
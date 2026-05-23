# Use carry variable to add two values and carry forward for next calculation
# For next value calculation include carry and create node val with carry % 10
# After that update carry as carry // 10
# Make the above operation until carry or value1 or value2 has any value.

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        carry = 0
        dummy = ListNode(-1)
        cur_node = dummy

        while carry or l1 or l2:

            value1 = l1.val if l1 else 0
            value2 = l2.val if l2 else 0

            carry = value1 + value2 + carry
            cur_node.next = ListNode(carry % 10)
            carry = carry // 10

            cur_node = cur_node.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        return dummy.next
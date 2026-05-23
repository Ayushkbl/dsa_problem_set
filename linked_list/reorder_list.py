# findMiddle() -> finds the middle in the linked list using fast and slow pointers
# reverseSecondHalf() -> Reverses the second half of the linked list
# reorderList() -> Iterates through first and second half to create the reordered list

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        # If the linked list contains no or one element return as it is
        if not head or not head.next:
            return
        
        middle = self.findMiddle(head)
        second_half = self.reverseSecondHalf(middle)

        # Create a reorder list by traversing from first and last
        first_half = head
        tail = None

        while first_half and second_half:
            next_first = first_half.next
            next_second = second_half.next # type: ignore

            first_half.next = second_half
            second_half.next = next_first # type: ignore
            
            tail = second_half

            first_half = next_first
            second_half = next_second
        
        if first_half:
            tail.next = first_half # type: ignore
            
    
    def findMiddle(self, head: Optional[ListNode]) -> ListNode:
        '''
        Takes head of the linked list as the input
        Finds the middle node in the linked list
        Returns the middle node
        '''
        
        slow, fast = head, head.next # type: ignore

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next # type: ignore
        
        return slow # type: ignore

    def reverseSecondHalf(self, middle) -> list[ListNode]:
        '''
        Takes middle node as input
        Create two half from the Linked list, where the 2nd half is reversed
        Returns the 1st element in the 2nd half formed
        '''

        # Reverse the list after the middle node
        prev, cur = middle, middle.next 

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        
        middle.next.next = None
        middle.next = None

        return prev
# Use min_heap to store the head node details for all the lists.
# Pop from min_heap, merge in new list, store the next node of the list where popped.
# Follow the above steps and create the new list.

import heapq
from typing import List, Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        min_heap = []
        dummy = ListNode(-1)
        cur = dummy

        for head in lists:
            if head:
                heapq.heappush(min_heap, (head.val, id(head), head))
        
        while min_heap:
            _, _, next_node = heapq.heappop(min_heap)

            cur.next = next_node
            cur = cur.next

            if next_node.next:
                next_node = next_node.next
                heapq.heappush(min_heap, (next_node.val, id(next_node), next_node))
        
        return dummy.next
# createOldNewNodeMap() -> Creates a dictionary with key as Old Node and value as new Node
# createNewLinkedList() -> start from head and create a new linked list using old_new_node_map dictionary
# Return the value of head for old linked list from old_new_node_map

from typing import Optional

# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Optional[Node]' = None, random: 'Optional[Node]' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        if not head:
            return

        old_new_node_map = self.createOldNewNodeMap(head)

        self.createNewLinkedList(head, old_new_node_map)

        return old_new_node_map[head]


    def createOldNewNodeMap(self, head):

        old_new_node_map = dict()
        cur = head

        while cur:
            new_node = Node(cur.val)
            old_new_node_map[cur] = new_node
            cur = cur.next
        
        return old_new_node_map
    
    def createNewLinkedList(self, old_ll, old_new_node_map):

        while old_ll:
            new_ll = old_new_node_map.get(old_ll, None)
            new_ll.next = old_new_node_map.get(old_ll.next, None)
            new_ll.random = old_new_node_map.get(old_ll.random, None)

            new_ll = new_ll.next
            old_ll = old_ll.next
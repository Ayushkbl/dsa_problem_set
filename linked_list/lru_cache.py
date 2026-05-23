# Create two data structure linked list and dictionary
    # Linked List: Stores the key value pair with first and last node pointer
    # Dictionary: Store the key and value as node of the linked list.
# Create two dummy left and right node, with left.next = right
# Get -> Fetch the node and update the node to just before right
# Put -> Inserts the node to the right, and insert the key and node in dictionary
#        If the key already exists, update the node value and update in dictionary
#        If the size of LRU crosses its capacity, then pop the leftmost node.

class Node:

    def __init__(self, key, val):
        self.key, self.val = key, val
        self.next, self.prev = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.left, self.right = Node(0,0), Node(0,0)
        self.cache_set = {}
        self.left.next, self.right.prev = self.right, self.left # type: ignore
        self.size = capacity

    def get(self, key: int) -> int:

        if key in self.cache_set:
            tmp_node = self.remove_node(self.cache_set[key])
            self.insert_node(tmp_node)
            return self.cache_set[key].val
        
        return -1

    def put(self, key: int, value: int) -> None:
        
        if key in self.cache_set:
            self.remove_node(self.cache_set[key])
        else:
            self.size -= 1
        self.cache_set[key] = Node(key, value)
        self.insert_node(self.cache_set[key])

        if self.size < 0:
            lru = self.remove_node(self.left.next)
            del self.cache_set[lru.key] # type: ignore
            self.size += 1
        
    def remove_node(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
        return node

    def insert_node(self, node):
        node.prev, node.next = self.right.prev, self.right
        self.right.prev.next, self.right.prev = node, node # type: ignore

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

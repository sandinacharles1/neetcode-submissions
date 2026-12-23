'''
Get O(1)
Put O(1)
Cache definition: A stored list of N most recently used items. So it's a list. Except, we cant to alter this list in O(1) time with the put operation -> Linked List. However, we can't easily find items in a linked list O(n) time. Hashmaps may be another good item to implement because they allow you to find things. So, if each value in the cache has a known key, we could use it to find the value and update it, and use a key as reference

key_to_node -> use key to get node location. Then, we move it to the head since it was accessed
store tail -> That will be the thing we pop whenever we add a new value. 
store head -> we will move things near the dummy head node to add a new value
Since we have to both add from the head to the next, and the tail to before, we make it doubly linked

'''
class ListNode:
    def __init__(self, key=0, value=0):
        self.next = None
        self.prev = None
        self.key = key
        self.value = value

class LRUCache:

    def __init__(self, capacity: int):
        self.key_to_node = dict() #key to ListNode
        self.capacity = capacity
        self.head = ListNode() 
        self.tail = ListNode()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
        del self.key_to_node[node.key]
    
    def _remove_lru(self):
        lru_node = self.tail.prev
        self._remove(lru_node)

    def _add_to_head(self,curr_node):
        mru_node = self.head.next
        self.key_to_node[curr_node.key] = curr_node
        mru_node.prev, curr_node.next = curr_node, mru_node
        self.head.next, curr_node.prev = curr_node, self.head


    def get(self, key: int) -> int:
        if key in self.key_to_node:
            node = self.key_to_node[key]
            self._remove(node)
            self._add_to_head(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.key_to_node:
            old_node = self.key_to_node[key]
            self._remove(old_node)
        
        node = ListNode(key, value) 
        self._add_to_head(node)

        if len(self.key_to_node) > self.capacity:
            self._remove_lru()
        
        

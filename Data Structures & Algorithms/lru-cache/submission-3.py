class ListNode:
    def __init__(self,key=None, value=None):
        self.prev = None
        self.next = None
        self.key = key
        self.value = value
        

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head, self.tail = ListNode(), ListNode()
        self.head.next, self.tail.prev = self.tail, self.head
        self.key_to_node = {}
    
    def _remove_node(self, node):
        prev_node, next_node = node.prev, node.next
        prev_node.next, next_node.prev = next_node, prev_node
        del self.key_to_node[node.key]
    
    def _add_to_head(self,node):
        self.key_to_node[node.key] = node
        mru_node = self.head.next

        mru_node.prev = node
        node.next = mru_node
        
        self.head.next = node
        node.prev = self.head

    def _remove_lru(self):
        node = self.tail.prev
        self._remove_node(node)
    
    def get(self, key: int) -> int:
        if key in self.key_to_node:
            node = self.key_to_node[key]
            self._remove_node(node)
            self._add_to_head(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.key_to_node:
            self._remove_node(self.key_to_node[key])
        
        node = ListNode(key, value)
        self._add_to_head(node)

        if len(self.key_to_node) > self.capacity:
            self._remove_lru()

class Node:

    def __init__(self, key, value, prev=None, next=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node('H','H')
        self.tail = Node('T','T')
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        node = self.cache.get(key,None)
        if not node: return -1
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node
        return node.value

    def put(self, key: int, value: int) -> None:
        new_node = self.cache.get(key,None)
        if new_node:
            new_node.value = value
            node_prev = new_node.prev
            node_next = new_node.next
            node_prev.next = node_next
            node_next.prev = node_prev
            prev = self.tail.prev
            new_node.prev = prev
            prev.next = new_node
            new_node.next = self.tail
            self.tail.prev = new_node
        else:
            prev = self.tail.prev
            new_node = Node(key,value)
            prev.next = new_node
            new_node.prev = prev
            new_node.next = self.tail
            self.tail.prev = new_node
            self.cache[key] = new_node
            if len(self.cache) > self.capacity:
                node = self.head.next
                nxt = node.next
                self.head.next = nxt
                nxt.prev = self.head
                node.next = None
                node.prev = None
                self.cache.pop(node.key)
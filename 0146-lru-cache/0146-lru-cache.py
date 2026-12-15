class Node:

  def __init__(self, key: int = 0, val: int = 0):
    self.key = key
    self.val = val
    self.prev = None
    self.next = None


class LRUCache:

  def __init__(self, capacity: int):
    self.cap = capacity
    self.cache = {}  # key -> Node

    # Dummy sentinels: head (LRU side) <-> tail (MRU side)
    self.head = Node()
    self.tail = Node()
    self.head.next = self.tail
    self.tail.prev = self.head

  def _remove(self, node: Node) -> None:
    """Unlink an existing node from the doubly linked list."""
    prev_node, next_node = node.prev, node.next
    prev_node.next = next_node
    next_node.prev = prev_node

  def _insert_mru(self, node: Node) -> None:
    """Insert a node right before tail (Most Recently Used position)."""
    prev_node = self.tail.prev
    prev_node.next = node
    node.prev = prev_node
    node.next = self.tail
    self.tail.prev = node

  def get(self, key: int) -> int:
    if key not in self.cache:
      return -1

    node = self.cache[key]
    self._remove(node)
    self._insert_mru(node)
    return node.val

  def put(self, key: int, value: int) -> None:
    if key in self.cache:
      self._remove(self.cache[key])

    new_node = Node(key, value)
    self.cache[key] = new_node
    self._insert_mru(new_node)

    if len(self.cache) > self.cap:
      # Evict the Least Recently Used node (right after dummy head)
      lru = self.head.next
      self._remove(lru)
      del self.cache[lru.key]
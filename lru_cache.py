import threading
import time


class Node:
    def __init__(self, key, value, ttl):
        self.key = key
        self.value = value
        self.expire = time.time() + ttl
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail nodes
        self.head = Node(None, None, float("inf"))
        self.tail = Node(None, None, float("inf"))

        self.head.next = self.tail
        self.tail.prev = self.head

        self.lock = threading.Lock()

        # Start cleanup thread
        cleaner = threading.Thread(target=self.cleanup, daemon=True)
        cleaner.start()

    # ------------------------
    # Doubly Linked List Helpers
    # ------------------------

    def _remove(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    def _insert_front(self, node):
        first = self.head.next

        node.next = first
        node.prev = self.head

        self.head.next = node
        first.prev = node

    # ------------------------
    # Cache Operations
    # ------------------------

    def get(self, key):
        with self.lock:

            if key not in self.cache:
                return None

            node = self.cache[key]

            if node.expire <= time.time():
                self._remove(node)
                del self.cache[key]
                return None

            self._remove(node)
            self._insert_front(node)

            return node.value

    def put(self, key, value, ttl):
        with self.lock:

            if key in self.cache:
                old = self.cache[key]
                self._remove(old)
                del self.cache[key]

            node = Node(key, value, ttl)

            self.cache[key] = node
            self._insert_front(node)

            if len(self.cache) > self.capacity:
                lru = self.tail.prev

                self._remove(lru)
                del self.cache[lru.key]

    def delete(self, key):
        with self.lock:

            if key in self.cache:
                node = self.cache[key]

                self._remove(node)
                del self.cache[key]

    def size(self):
        with self.lock:
            return len(self.cache)

    def clear(self):
        with self.lock:
            self.cache.clear()

            self.head.next = self.tail
            self.tail.prev = self.head

    # ------------------------
    # Background Cleanup Thread
    # ------------------------

    def cleanup(self):
        while True:
            time.sleep(1)

            with self.lock:

                now = time.time()

                expired = []

                for key, node in list(self.cache.items()):
                    if node.expire <= now:
                        expired.append(key)

                for key in expired:
                    node = self.cache[key]
                    self._remove(node)
                    del self.cache[key]

    # ------------------------
    # Display Cache
    # ------------------------

    def display(self):
        current = self.head.next

        while current != self.tail:
            print(f"{current.key}:{current.value}", end=" -> ")
            current = current.next

        print("END")


# ------------------------
# Demo
# ------------------------

if __name__ == "__main__":

    cache = LRUCache(3)

    print("Adding A, B, C...")
    cache.put("A", 10, 10)
    cache.put("B", 20, 10)
    cache.put("C", 30, 10)

    print("\nCache:")
    cache.display()

    print("\nAccess A")
    print("Value:", cache.get("A"))

    print("\nInsert D")
    cache.put("D", 40, 10)

    print("\nCache after LRU eviction:")
    cache.display()

    print("\nCurrent Size:", cache.size())

    print("\nWaiting 11 seconds for TTL to expire...")
    time.sleep(11)

    print("\nCache after TTL expiry:")
    cache.display()

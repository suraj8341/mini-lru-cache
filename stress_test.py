import threading
import random
from lru_cache import LRUCache


cache = LRUCache(100)


def worker():

    for i in range(5000):

        key = random.randint(1, 200)

        cache.put(key, i, 20)

        cache.get(key)


threads = []

for i in range(20):

    t = threading.Thread(target=worker)

    threads.append(t)

    t.start()


for t in threads:
    t.join()


print("===================================")
print("Stress Test Completed Successfully")
print("Current Cache Size:", cache.size())
print("===================================")
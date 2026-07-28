import time
import unittest
from lru_cache import LRUCache


class TestLRUCache(unittest.TestCase):

    def setUp(self):
        self.cache = LRUCache(2)

    def test_put_get(self):
        self.cache.put("A", 10, 10)
        self.assertEqual(self.cache.get("A"), 10)

    def test_cache_miss(self):
        self.assertIsNone(self.cache.get("X"))

    def test_lru_eviction(self):
        self.cache.put("A", 1, 10)
        self.cache.put("B", 2, 10)

        self.cache.get("A")

        self.cache.put("C", 3, 10)

        self.assertIsNone(self.cache.get("B"))
        self.assertEqual(self.cache.get("A"), 1)
        self.assertEqual(self.cache.get("C"), 3)

    def test_ttl(self):
        self.cache.put("A", 100, 2)

        time.sleep(3)

        self.assertIsNone(self.cache.get("A"))

    def test_update(self):
        self.cache.put("A", 10, 10)
        self.cache.put("A", 50, 10)

        self.assertEqual(self.cache.get("A"), 50)


if __name__ == "__main__":
    unittest.main()
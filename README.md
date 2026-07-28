# Mini LRU Cache with TTL

## Overview

This project implements a thread-safe Least Recently Used (LRU) Cache in Python with Time-To-Live (TTL) support.

The cache provides O(1) get and put operations using:

- HashMap (Dictionary)
- Doubly Linked List

Additional features include:

- Thread Safety
- Background TTL Cleanup
- Automatic LRU Eviction
- Stress Testing

---

## Features

- O(1) Get
- O(1) Put
- TTL Expiration
- Thread Safe
- Background Cleaner Thread
- Unit Tests
- Stress Test

---

## Project Structure

```
mini-lru-cache/
│
├── lru_cache.py
├── test_cache.py
├── stress_test.py
├── README.md
└── requirements.txt
```

---

## Run

```
python lru_cache.py
```

Run Tests

```
python test_cache.py
```

Run Stress Test

```
python stress_test.py
```

---

## Time Complexity

| Operation | Complexity |
|------------|------------|
| Get | O(1) |
| Put | O(1) |
| Delete | O(1) |

---

## Future Improvements

- Persistent Storage
- LFU Cache
- Async Support
- Metrics Dashboard

---

## Author

Suraj Neemkar
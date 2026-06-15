from solution import LRUCache


# --- sample cases from leetcode ---

def test_sample_1():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # evicts key 2
    assert cache.get(2) == -1
    cache.put(4, 4)  # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_update_existing_key():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)  # update, not insert
    assert cache.get(1) == 10
    cache.put(3, 3)  # should evict 2, not 1
    assert cache.get(2) == -1
    assert cache.get(1) == 10


def test_get_missing_returns_minus_one():
    cache = LRUCache(1)
    assert cache.get(99) == -1


# --- edge cases ---

def test_capacity_one():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)  # evicts 1
    assert cache.get(1) == -1
    assert cache.get(2) == 2


def test_get_promotes_recency():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1  # 1 is now most recent
    cache.put(3, 3)  # should evict 2
    assert cache.get(2) == -1
    assert cache.get(1) == 1
    assert cache.get(3) == 3

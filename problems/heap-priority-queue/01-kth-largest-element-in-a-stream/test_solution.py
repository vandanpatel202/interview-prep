from solution import KthLargest


# --- sample cases from leetcode ---

def test_sample_1():
    kth = KthLargest(3, [4, 5, 8, 2])
    assert kth.add(3) == 4
    assert kth.add(5) == 5
    assert kth.add(10) == 5
    assert kth.add(9) == 8
    assert kth.add(4) == 8


def test_sample_2_k_equals_one_empty_init():
    kth = KthLargest(1, [])
    assert kth.add(-3) == -3
    assert kth.add(-2) == -2
    assert kth.add(-4) == -2
    assert kth.add(0) == 0
    assert kth.add(4) == 4


# --- edge cases ---

def test_init_has_exactly_k_elements():
    kth = KthLargest(2, [0])
    assert kth.add(1) == 0
    assert kth.add(2) == 1


def test_duplicates_in_stream():
    kth = KthLargest(2, [5, 5, 5])
    assert kth.add(5) == 5
    assert kth.add(6) == 5
    assert kth.add(7) == 6


def test_negatives_only():
    kth = KthLargest(3, [-10, -5, -7])
    assert kth.add(-3) == -5
    assert kth.add(-1) == -3

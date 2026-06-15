from solution import MinStack


# --- sample cases from leetcode ---

def test_sample_sequence():
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2


def test_min_after_push_smaller():
    ms = MinStack()
    ms.push(1)
    ms.push(2)
    assert ms.getMin() == 1
    ms.push(0)
    assert ms.getMin() == 0
    ms.pop()
    assert ms.getMin() == 1


# --- edge cases ---

def test_single_element():
    ms = MinStack()
    ms.push(5)
    assert ms.top() == 5
    assert ms.getMin() == 5


def test_duplicates_min():
    ms = MinStack()
    ms.push(2)
    ms.push(2)
    ms.push(2)
    assert ms.getMin() == 2
    ms.pop()
    assert ms.getMin() == 2
    ms.pop()
    assert ms.getMin() == 2


def test_decreasing_then_pop():
    ms = MinStack()
    for v in [5, 4, 3, 2, 1]:
        ms.push(v)
    assert ms.getMin() == 1
    ms.pop()
    assert ms.getMin() == 2
    ms.pop()
    assert ms.getMin() == 3

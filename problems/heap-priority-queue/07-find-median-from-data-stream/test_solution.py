from solution import MedianFinder

EPS = 1e-5


# --- sample cases from leetcode ---

def test_sample_1():
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert abs(mf.findMedian() - 1.5) < EPS
    mf.addNum(3)
    assert abs(mf.findMedian() - 2.0) < EPS


def test_sample_2_single_element():
    mf = MedianFinder()
    mf.addNum(7)
    assert abs(mf.findMedian() - 7.0) < EPS


def test_sample_3_unsorted_inserts():
    mf = MedianFinder()
    for x in [4, 1, 3, 2]:
        mf.addNum(x)
    assert abs(mf.findMedian() - 2.5) < EPS


# --- edge cases ---

def test_negatives_and_positives():
    mf = MedianFinder()
    for x in [-5, -1, 0, 1, 5]:
        mf.addNum(x)
    assert abs(mf.findMedian() - 0.0) < EPS


def test_all_duplicates():
    mf = MedianFinder()
    for _ in range(5):
        mf.addNum(3)
    assert abs(mf.findMedian() - 3.0) < EPS


def test_interleaved_add_and_query():
    mf = MedianFinder()
    mf.addNum(10)
    assert abs(mf.findMedian() - 10.0) < EPS
    mf.addNum(20)
    assert abs(mf.findMedian() - 15.0) < EPS
    mf.addNum(5)
    assert abs(mf.findMedian() - 10.0) < EPS
    mf.addNum(15)
    assert abs(mf.findMedian() - 12.5) < EPS


def test_descending_inserts():
    mf = MedianFinder()
    for x in [9, 8, 7, 6, 5, 4, 3, 2, 1]:
        mf.addNum(x)
    assert abs(mf.findMedian() - 5.0) < EPS

from solution import DetectSquares


# --- sample cases from leetcode ---

def test_sample_1_official():
    ds = DetectSquares()
    ds.add([3, 10])
    ds.add([11, 2])
    ds.add([3, 2])
    assert ds.count([11, 10]) == 1
    assert ds.count([14, 8]) == 0
    ds.add([11, 2])
    assert ds.count([11, 10]) == 2


def test_sample_2_unit_square():
    ds = DetectSquares()
    ds.add([1, 1])
    ds.add([2, 2])
    ds.add([1, 2])
    ds.add([2, 1])
    assert ds.count([1, 1]) == 1


# --- edge cases ---

def test_no_points_yet():
    ds = DetectSquares()
    assert ds.count([5, 5]) == 0


def test_zero_area_excluded():
    ds = DetectSquares()
    ds.add([0, 0])
    ds.add([0, 0])
    ds.add([0, 0])
    # query point coincides with stored point -> no positive-area square
    assert ds.count([0, 0]) == 0


def test_origin_square():
    ds = DetectSquares()
    ds.add([0, 0])
    ds.add([0, 2])
    ds.add([2, 0])
    assert ds.count([2, 2]) == 1

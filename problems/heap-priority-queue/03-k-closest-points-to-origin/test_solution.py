from solution import Solution

sol = Solution()


def _as_set(points):
    """K Closest allows any order; compare as a set of point-tuples."""
    return sorted(tuple(p) for p in points)


# --- sample cases from leetcode ---

def test_sample_1():
    got = sol.kClosest([[1, 3], [-2, 2]], 1)
    assert _as_set(got) == _as_set([[-2, 2]])


def test_sample_2():
    got = sol.kClosest([[3, 3], [5, -1], [-2, 4]], 2)
    assert _as_set(got) == _as_set([[3, 3], [-2, 4]])


def test_sample_3_all_points_returned():
    got = sol.kClosest([[0, 1], [1, 0]], 2)
    assert _as_set(got) == _as_set([[0, 1], [1, 0]])


# --- edge cases ---

def test_single_point():
    got = sol.kClosest([[7, 8]], 1)
    assert _as_set(got) == _as_set([[7, 8]])


def test_k_equals_n():
    pts = [[1, 1], [-1, -1], [2, 2], [-2, -2]]
    got = sol.kClosest(pts, 4)
    assert _as_set(got) == _as_set(pts)


def test_origin_included():
    got = sol.kClosest([[0, 0], [3, 4], [1, 1]], 2)
    assert _as_set(got) == _as_set([[0, 0], [1, 1]])


def test_negative_coords():
    got = sol.kClosest([[-5, -5], [-1, -1], [-3, -3]], 2)
    assert _as_set(got) == _as_set([[-1, -1], [-3, -3]])

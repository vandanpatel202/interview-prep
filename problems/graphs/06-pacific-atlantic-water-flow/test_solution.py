from solution import Solution

sol = Solution()


def _normalize(coords):
    """Return coords as a sorted list of [r, c] for order-insensitive comparison."""
    return sorted([list(c) for c in coords])


# --- sample cases from leetcode ---

def test_sample_1():
    heights = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    assert _normalize(sol.pacificAtlantic(heights)) == _normalize(expected)


def test_sample_2_single_cell():
    assert _normalize(sol.pacificAtlantic([[1]])) == [[0, 0]]


def test_sample_3_two_by_two():
    heights = [[2, 1], [1, 2]]
    expected = [[0, 0], [0, 1], [1, 0], [1, 1]]
    assert _normalize(sol.pacificAtlantic(heights)) == _normalize(expected)


# --- edge cases ---

def test_single_row():
    # Every cell touches both Pacific (top) and Atlantic (bottom) in a 1-row grid.
    heights = [[3, 3, 3]]
    expected = [[0, 0], [0, 1], [0, 2]]
    assert _normalize(sol.pacificAtlantic(heights)) == _normalize(expected)


def test_single_column():
    heights = [[1], [2], [3]]
    expected = [[0, 0], [1, 0], [2, 0]]
    assert _normalize(sol.pacificAtlantic(heights)) == _normalize(expected)


def test_uniform_height_all_reach_both():
    heights = [[5, 5], [5, 5]]
    expected = [[0, 0], [0, 1], [1, 0], [1, 1]]
    assert _normalize(sol.pacificAtlantic(heights)) == _normalize(expected)

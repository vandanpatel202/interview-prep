from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_classic():
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_sample_minimal():
    assert sol.maxArea([1, 1]) == 1


# --- edge cases ---

def test_two_tall_lines():
    assert sol.maxArea([4, 3, 2, 1, 4]) == 16


def test_strictly_increasing():
    # Best pair = (4, 8) with min height 5 and width 4 → 20
    assert sol.maxArea([1, 2, 4, 3, 5, 6, 8, 3, 7]) == 35


def test_all_same_height():
    # min * width = 5 * 4 = 20
    assert sol.maxArea([5, 5, 5, 5, 5]) == 20


def test_one_zero_height():
    # zero width means container has 0 area regardless of the partner
    assert sol.maxArea([0, 5]) == 0


def test_v_shape():
    # Best is the outer pair: min(7,9) * 6 = 42
    assert sol.maxArea([7, 1, 2, 3, 4, 5, 9]) == 42

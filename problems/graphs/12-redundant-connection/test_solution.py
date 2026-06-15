from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_triangle():
    assert sol.findRedundantConnection([[1, 2], [1, 3], [2, 3]]) == [2, 3]


def test_sample_2_pentagon_tail():
    edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    assert sol.findRedundantConnection(edges) == [1, 4]


# --- edge cases ---

def test_minimum_size_three_nodes():
    # Smallest valid input (n=3 per constraints).
    assert sol.findRedundantConnection([[1, 2], [2, 3], [1, 3]]) == [1, 3]


def test_redundant_is_last_edge():
    # Tree 1-2, 2-3, 3-4 then redundant 1-4 added at the end.
    edges = [[1, 2], [2, 3], [3, 4], [1, 4]]
    assert sol.findRedundantConnection(edges) == [1, 4]


def test_redundant_in_middle_returns_later_cycle_edge():
    # Tree 1-2, 1-3, 1-4; then 3-4 closes a cycle, 4-5 extends the tree.
    edges = [[1, 2], [1, 3], [1, 4], [3, 4], [4, 5]]
    assert sol.findRedundantConnection(edges) == [3, 4]

from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_two_components():
    assert sol.countComponents(5, [[0, 1], [1, 2], [3, 4]]) == 2


def test_sample_2_single_component():
    assert sol.countComponents(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == 1


def test_sample_3_no_edges():
    assert sol.countComponents(4, []) == 4


# --- edge cases ---

def test_single_node():
    assert sol.countComponents(1, []) == 1


def test_disjoint_pairs():
    assert sol.countComponents(6, [[0, 1], [2, 3], [4, 5]]) == 3


def test_redundant_edges_same_component():
    # Triangle: still one component despite 3 edges on 3 nodes.
    assert sol.countComponents(3, [[0, 1], [1, 2], [0, 2]]) == 1

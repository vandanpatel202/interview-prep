from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_valid_tree():
    assert sol.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True


def test_sample_2_has_cycle():
    assert sol.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False


def test_sample_3_disconnected():
    assert sol.validTree(4, [[0, 1], [2, 3]]) is False


# --- edge cases ---

def test_single_node_no_edges():
    assert sol.validTree(1, []) is True


def test_two_nodes_one_edge():
    assert sol.validTree(2, [[0, 1]]) is True


def test_two_nodes_no_edge():
    assert sol.validTree(2, []) is False

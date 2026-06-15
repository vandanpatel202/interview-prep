from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.networkDelayTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2


def test_sample_2():
    assert sol.networkDelayTime([[1, 2, 1]], 2, 1) == 1


def test_sample_3_unreachable():
    assert sol.networkDelayTime([[1, 2, 1]], 2, 2) == -1


# --- edge cases ---

def test_single_node():
    assert sol.networkDelayTime([], 1, 1) == 0


def test_multiple_paths_take_shortest():
    # 1->2 direct cost 5, 1->3->2 cost 3
    assert sol.networkDelayTime([[1, 2, 5], [1, 3, 1], [3, 2, 2]], 3, 1) == 3


def test_disconnected_node():
    # node 3 unreachable from 1
    assert sol.networkDelayTime([[1, 2, 1]], 3, 1) == -1

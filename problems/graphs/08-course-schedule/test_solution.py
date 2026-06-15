from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_linear():
    assert sol.canFinish(2, [[1, 0]]) is True


def test_sample_2_cycle():
    assert sol.canFinish(2, [[1, 0], [0, 1]]) is False


def test_sample_3_chain():
    assert sol.canFinish(4, [[1, 0], [2, 1], [3, 2]]) is True


# --- edge cases ---

def test_no_prerequisites():
    assert sol.canFinish(5, []) is True


def test_self_loop_is_cycle():
    assert sol.canFinish(1, [[0, 0]]) is False


def test_large_dag_no_cycle():
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]]
    assert sol.canFinish(5, prereqs) is True

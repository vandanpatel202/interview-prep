from solution import Solution

sol = Solution()


def _is_valid_topo_order(order, num_courses, prerequisites):
    """Verify `order` is a permutation of [0, num_courses) respecting every (a, b) pair (b before a)."""
    if len(order) != num_courses:
        return False
    if sorted(order) != list(range(num_courses)):
        return False
    position = {course: i for i, course in enumerate(order)}
    for a, b in prerequisites:
        if position[b] >= position[a]:
            return False
    return True


# --- sample cases from leetcode ---

def test_sample_1_simple():
    order = sol.findOrder(2, [[1, 0]])
    assert _is_valid_topo_order(order, 2, [[1, 0]])


def test_sample_2_diamond():
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    order = sol.findOrder(4, prereqs)
    assert _is_valid_topo_order(order, 4, prereqs)


def test_sample_3_single_course():
    assert sol.findOrder(1, []) == [0]


# --- edge cases ---

def test_cycle_returns_empty():
    assert sol.findOrder(2, [[0, 1], [1, 0]]) == []


def test_no_prereqs_any_perm():
    order = sol.findOrder(3, [])
    assert _is_valid_topo_order(order, 3, [])


def test_linear_chain():
    prereqs = [[1, 0], [2, 1], [3, 2]]
    order = sol.findOrder(4, prereqs)
    assert _is_valid_topo_order(order, 4, prereqs)

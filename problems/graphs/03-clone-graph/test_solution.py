from solution import Node, Solution

sol = Solution()


def build_graph(adj_list):
    """Build a graph from a 1-indexed adjacency list. Returns the node with val=1 or None."""
    if not adj_list:
        return None
    nodes = [Node(i + 1) for i in range(len(adj_list))]
    for i, neighbors in enumerate(adj_list):
        nodes[i].neighbors = [nodes[j - 1] for j in neighbors]
    return nodes[0]


def to_adj_list(node):
    """Serialize a graph back into a 1-indexed adjacency list keyed by node val."""
    if node is None:
        return []
    seen = {}
    order = []

    def dfs(cur):
        if cur.val in seen:
            return
        seen[cur.val] = cur
        order.append(cur.val)
        for nb in cur.neighbors:
            dfs(nb)

    dfs(node)
    # produce adjacency list ordered by val ascending
    vals = sorted(seen.keys())
    val_to_idx = {v: i for i, v in enumerate(vals)}
    result = [[] for _ in vals]
    for v in vals:
        result[val_to_idx[v]] = [nb.val for nb in seen[v].neighbors]
    return result


def assert_deep_copy(original, clone):
    """Verify clone is structurally equal but uses distinct node objects."""
    if original is None:
        assert clone is None
        return
    mapping = {}  # id(original_node) -> clone_node

    def walk(o, c):
        assert o is not c, "clone reused original node object"
        assert o.val == c.val
        if id(o) in mapping:
            assert mapping[id(o)] is c
            return
        mapping[id(o)] = c
        assert len(o.neighbors) == len(c.neighbors)
        for on, cn in zip(o.neighbors, c.neighbors):
            walk(on, cn)

    walk(original, clone)


# --- sample cases from leetcode ---

def test_sample_1_square():
    adj = [[2, 4], [1, 3], [2, 4], [1, 3]]
    original = build_graph(adj)
    clone = sol.cloneGraph(original)
    assert to_adj_list(clone) == adj
    assert_deep_copy(original, clone)


def test_sample_2_single_node_no_neighbors():
    adj = [[]]
    original = build_graph(adj)
    clone = sol.cloneGraph(original)
    assert to_adj_list(clone) == adj
    assert_deep_copy(original, clone)


def test_sample_3_empty_graph():
    assert sol.cloneGraph(None) is None


# --- edge cases ---

def test_two_node_graph():
    adj = [[2], [1]]
    original = build_graph(adj)
    clone = sol.cloneGraph(original)
    assert to_adj_list(clone) == adj
    assert_deep_copy(original, clone)


def test_triangle():
    adj = [[2, 3], [1, 3], [1, 2]]
    original = build_graph(adj)
    clone = sol.cloneGraph(original)
    assert to_adj_list(clone) == adj
    assert_deep_copy(original, clone)

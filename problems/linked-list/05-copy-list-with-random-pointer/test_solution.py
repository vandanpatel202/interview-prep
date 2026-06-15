from typing import List, Optional

from solution import Node, Solution

sol = Solution()


def _build(spec: List[List]) -> Optional[Node]:
    """Build a list from leetcode-style [[val, random_index], ...]."""
    if not spec:
        return None
    nodes = [Node(val) for val, _ in spec]
    for i, (_, rand_idx) in enumerate(spec):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]
    return nodes[0]


def _to_spec(head: Optional[Node]) -> List[List]:
    """Convert a list back to [[val, random_index], ...] form."""
    nodes = []
    cur = head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next
    index = {n: i for i, n in enumerate(nodes)}
    return [[n.val, index[n.random] if n.random is not None else None] for n in nodes]


def _assert_deep_copy(original: Optional[Node], copy: Optional[Node]):
    """Walk both lists in parallel; confirm copy's nodes are distinct objects."""
    a, b = original, copy
    while a is not None and b is not None:
        assert a is not b, "copy must allocate fresh nodes"
        if a.random is not None:
            assert b.random is not None and b.random is not a.random
        a, b = a.next, b.next
    assert a is None and b is None


# --- sample cases from leetcode ---

def test_sample_1():
    spec = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    head = _build(spec)
    copy = sol.copyRandomList(head)
    assert _to_spec(copy) == spec
    _assert_deep_copy(head, copy)


def test_sample_2():
    spec = [[1, 1], [2, 1]]
    head = _build(spec)
    copy = sol.copyRandomList(head)
    assert _to_spec(copy) == spec
    _assert_deep_copy(head, copy)


def test_sample_3_empty():
    assert sol.copyRandomList(None) is None


# --- edge cases ---

def test_single_self_loop_random():
    head = Node(5)
    head.random = head
    copy = sol.copyRandomList(head)
    assert copy is not head
    assert copy.val == 5
    assert copy.random is copy


def test_all_randoms_null():
    spec = [[1, None], [2, None], [3, None]]
    head = _build(spec)
    copy = sol.copyRandomList(head)
    assert _to_spec(copy) == spec
    _assert_deep_copy(head, copy)

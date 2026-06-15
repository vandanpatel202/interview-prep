from collections import deque
from typing import List, Optional

from solution import Codec, TreeNode


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build a binary tree from LC level-order array form with None as null."""
    if not values:
        return None
    it = iter(values)
    root_val = next(it)
    if root_val is None:
        return None
    root = TreeNode(root_val)
    q = deque([root])
    for val in it:
        parent = q[0]
        if val is not None:
            parent.left = TreeNode(val)
            q.append(parent.left)
        try:
            rval = next(it)
        except StopIteration:
            break
        if rval is not None:
            parent.right = TreeNode(rval)
            q.append(parent.right)
        q.popleft()
    return root


def to_level_order(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Serialize a tree back to LC level-order array form (trim trailing Nones)."""
    if not root:
        return []
    out: List[Optional[int]] = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q.append(node.left)
        q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def round_trip(values: List[Optional[int]]) -> List[Optional[int]]:
    codec = Codec()
    tree = build_tree(values)
    data = codec.serialize(tree)
    assert isinstance(data, str)
    rebuilt = codec.deserialize(data)
    return to_level_order(rebuilt)


# --- sample cases from leetcode ---

def test_sample_1():
    assert round_trip([1, 2, 3, None, None, 4, 5]) == [1, 2, 3, None, None, 4, 5]


def test_sample_2_empty():
    assert round_trip([]) == []


def test_sample_3_single():
    assert round_trip([1]) == [1]


# --- edge cases ---

def test_left_skew():
    assert round_trip([1, 2, None, 3, None, 4]) == [1, 2, None, 3, None, 4]


def test_negative_values():
    assert round_trip([-1, -2, -3, -4, -5]) == [-1, -2, -3, -4, -5]

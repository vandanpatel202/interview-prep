from collections import deque
from typing import List, Optional

from solution import Solution, TreeNode

sol = Solution()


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


# --- sample cases from leetcode ---

def test_sample_1():
    tree = sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert to_level_order(tree) == [3, 9, 20, None, None, 15, 7]


def test_sample_2_single():
    tree = sol.buildTree([-1], [-1])
    assert to_level_order(tree) == [-1]


def test_sample_3_two_nodes():
    tree = sol.buildTree([1, 2], [2, 1])
    assert to_level_order(tree) == [1, 2]


# --- edge cases ---

def test_right_skew():
    tree = sol.buildTree([1, 2, 3], [1, 2, 3])
    assert to_level_order(tree) == [1, None, 2, None, 3]


def test_left_skew():
    tree = sol.buildTree([1, 2, 3], [3, 2, 1])
    assert to_level_order(tree) == [1, 2, None, 3]

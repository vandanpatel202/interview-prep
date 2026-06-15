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


# --- sample cases from leetcode ---

def test_sample_1_present():
    root = build_tree([3, 4, 5, 1, 2])
    sub = build_tree([4, 1, 2])
    assert sol.isSubtree(root, sub) is True


def test_sample_2_extra_child_breaks_match():
    root = build_tree([3, 4, 5, 1, 2, None, None, None, None, 0])
    sub = build_tree([4, 1, 2])
    assert sol.isSubtree(root, sub) is False


def test_sample_3_single_in_duplicates():
    root = build_tree([1, 1])
    sub = build_tree([1])
    assert sol.isSubtree(root, sub) is True


# --- edge cases ---

def test_empty_subroot():
    # An empty subRoot is considered a subtree of any tree
    assert sol.isSubtree(build_tree([1, 2, 3]), None) is True


def test_empty_root_nonempty_sub():
    assert sol.isSubtree(None, build_tree([1])) is False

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

def test_sample_1_equal():
    assert sol.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) is True


def test_sample_2_structure_differs():
    assert sol.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])) is False


def test_sample_3_values_differ():
    assert sol.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])) is False


# --- edge cases ---

def test_both_empty():
    assert sol.isSameTree(None, None) is True


def test_one_empty():
    assert sol.isSameTree(build_tree([1]), None) is False

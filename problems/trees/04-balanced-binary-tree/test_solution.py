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

def test_sample_1_balanced():
    assert sol.isBalanced(build_tree([3, 9, 20, None, None, 15, 7])) is True


def test_sample_2_unbalanced():
    assert sol.isBalanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])) is False


def test_sample_3_empty():
    assert sol.isBalanced(None) is True


# --- edge cases ---

def test_single_node():
    assert sol.isBalanced(build_tree([1])) is True


def test_left_skew_unbalanced():
    assert sol.isBalanced(build_tree([1, 2, None, 3])) is False

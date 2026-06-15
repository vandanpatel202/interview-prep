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

def test_sample_1_valid():
    assert sol.isValidBST(build_tree([2, 1, 3])) is True


def test_sample_2_invalid_inner():
    assert sol.isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False


def test_sample_3_single():
    assert sol.isValidBST(build_tree([1])) is True


# --- edge cases ---

def test_equal_values_not_strict():
    # equal value breaks strict BST
    assert sol.isValidBST(build_tree([1, 1])) is False


def test_ancestor_bound_violation():
    # right child of left subtree must still be < root
    assert sol.isValidBST(build_tree([10, 5, 15, None, None, 6, 20])) is False

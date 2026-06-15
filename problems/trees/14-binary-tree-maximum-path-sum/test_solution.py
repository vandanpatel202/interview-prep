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

def test_sample_1():
    assert sol.maxPathSum(build_tree([1, 2, 3])) == 6


def test_sample_2_skip_negative_root():
    assert sol.maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42


def test_sample_3_single_negative():
    assert sol.maxPathSum(build_tree([-3])) == -3


# --- edge cases ---

def test_all_negative_picks_least_negative():
    assert sol.maxPathSum(build_tree([-1, -2, -3])) == -1


def test_path_not_through_root():
    # best path is 15-20-7 = 42, not through -10
    assert sol.maxPathSum(build_tree([-10, -9, 20, None, None, 15, 7])) == 42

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
    assert sol.diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5])) == 3


def test_sample_2():
    assert sol.diameterOfBinaryTree(build_tree([1, 2])) == 1


def test_sample_3_single():
    assert sol.diameterOfBinaryTree(build_tree([1])) == 0


# --- edge cases ---

def test_left_skew():
    assert sol.diameterOfBinaryTree(build_tree([1, 2, None, 3, None, 4])) == 3


def test_path_not_through_root():
    # diameter is left-subtree internal path: 4-2-5 length 2, but root path goes through 1
    assert sol.diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5, None, None, 6, 7])) == 4

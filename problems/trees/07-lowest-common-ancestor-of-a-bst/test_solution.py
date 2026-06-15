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


def find(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    if not root:
        return None
    if root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)


# --- sample cases from leetcode ---

def test_sample_1_split_at_root():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    p, q = find(root, 2), find(root, 8)
    assert sol.lowestCommonAncestor(root, p, q).val == 6


def test_sample_2_ancestor_is_p():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    p, q = find(root, 2), find(root, 4)
    assert sol.lowestCommonAncestor(root, p, q).val == 2


def test_sample_3_two_node_tree():
    root = build_tree([2, 1])
    p, q = find(root, 2), find(root, 1)
    assert sol.lowestCommonAncestor(root, p, q).val == 2


# --- edge cases ---

def test_deep_split():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    p, q = find(root, 3), find(root, 5)
    assert sol.lowestCommonAncestor(root, p, q).val == 4


def test_p_is_ancestor_of_q_deep():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    p, q = find(root, 2), find(root, 5)
    assert sol.lowestCommonAncestor(root, p, q).val == 2

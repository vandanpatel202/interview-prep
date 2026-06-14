"""Reusable data structures for problems that LeetCode normally pre-defines.

Add helpers here only when a category actually needs them:
- linked_list.ListNode — added with Linked List category
- tree.TreeNode        — add when Trees category is scaffolded
- graph.Node           — add when Graphs category is scaffolded
"""

from .linked_list import ListNode, from_list, to_list

__all__ = ["ListNode", "from_list", "to_list"]

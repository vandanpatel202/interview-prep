"""
297. Serialize and Deserialize Binary Tree
https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement serialize")

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement deserialize")

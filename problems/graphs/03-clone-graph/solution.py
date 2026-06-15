"""
133. Clone Graph
https://leetcode.com/problems/clone-graph/
"""
from typing import List, Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List["Node"]] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement cloneGraph")

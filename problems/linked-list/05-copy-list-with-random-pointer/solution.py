"""
138. Copy List with Random Pointer
https://leetcode.com/problems/copy-list-with-random-pointer/
"""
from typing import Optional


class Node:
    def __init__(
        self,
        x: int,
        next: "Optional[Node]" = None,
        random: "Optional[Node]" = None,
    ):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement copyRandomList")

"""
217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/
"""
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        """
        Approach:
        Time:  O(?)
        Space: O(?)
        """
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False


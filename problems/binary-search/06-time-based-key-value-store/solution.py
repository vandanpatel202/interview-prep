"""
981. Time Based Key-Value Store
https://leetcode.com/problems/time-based-key-value-store/
"""


class TimeMap:
    def __init__(self):
        """
        Approach:
        Time:  set O(?), get O(?)
        Space: O(?)
        """
        raise NotImplementedError("implement TimeMap.__init__")

    def set(self, key: str, value: str, timestamp: int) -> None:
        raise NotImplementedError("implement TimeMap.set")

    def get(self, key: str, timestamp: int) -> str:
        raise NotImplementedError("implement TimeMap.get")

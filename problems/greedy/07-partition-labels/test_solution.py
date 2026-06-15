from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]


def test_sample_2_single_chunk():
    assert sol.partitionLabels("eccbbbbdec") == [10]


def test_sample_3_all_unique():
    assert sol.partitionLabels("abc") == [1, 1, 1]


# --- edge cases ---

def test_single_char():
    assert sol.partitionLabels("a") == [1]


def test_all_same_char():
    assert sol.partitionLabels("aaaa") == [4]


def test_two_partitions():
    assert sol.partitionLabels("abac") == [3, 1]

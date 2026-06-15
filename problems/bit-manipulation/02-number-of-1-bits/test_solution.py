from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.hammingWeight(11) == 3


def test_sample_2():
    assert sol.hammingWeight(128) == 1


def test_sample_3():
    assert sol.hammingWeight(2147483645) == 30


# --- edge cases ---

def test_one():
    assert sol.hammingWeight(1) == 1


def test_power_of_two():
    assert sol.hammingWeight(1024) == 1


def test_all_ones_32bit():
    assert sol.hammingWeight((1 << 31) - 1) == 31

from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.maxCoins([3, 1, 5, 8]) == 167


def test_sample_2():
    assert sol.maxCoins([1, 5]) == 10


def test_sample_3_single():
    assert sol.maxCoins([5]) == 5


# --- edge cases ---

def test_single_one():
    assert sol.maxCoins([1]) == 1


def test_two_equal():
    assert sol.maxCoins([3, 3]) == 12


def test_with_zero():
    # Optimal: burst 0 first (1*0*3=0), then 3 (1*3*4=12), then 4 (1*4*1=4) = 16.
    # Verified by brute-force permutation search.
    assert sol.maxCoins([0, 3, 4]) == 16

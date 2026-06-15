from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.reverseBits(43261596) == 964176192


def test_sample_2():
    assert sol.reverseBits(4294967293) == 3221225471


def test_sample_3_zero():
    assert sol.reverseBits(0) == 0


# --- edge cases ---

def test_all_ones():
    # 32 set bits reversed is still 32 set bits.
    assert sol.reverseBits(0xFFFFFFFF) == 0xFFFFFFFF


def test_one():
    # 1 -> high bit set
    assert sol.reverseBits(1) == 1 << 31


def test_high_bit_only():
    # high bit -> 1
    assert sol.reverseBits(1 << 31) == 1

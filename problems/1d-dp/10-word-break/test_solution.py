from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.wordBreak("leetcode", ["leet", "code"]) is True


def test_sample_2_reuse_word():
    assert sol.wordBreak("applepenapple", ["apple", "pen"]) is True


def test_sample_3_no_segmentation():
    assert sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


# --- edge cases ---

def test_single_word_match():
    assert sol.wordBreak("a", ["a"]) is True


def test_unmatchable_chars():
    assert sol.wordBreak("ab", ["a"]) is False


def test_overlapping_prefix_trap():
    # "aaaaaaa" with ["aaaa","aaa"] requires choosing the right split.
    assert sol.wordBreak("aaaaaaa", ["aaaa", "aaa"]) is True

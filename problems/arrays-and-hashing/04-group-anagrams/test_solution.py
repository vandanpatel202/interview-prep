from solution import Solution

sol = Solution()


def _normalize(groups):
    """Group order and within-group order are unconstrained — normalize for compare."""
    return sorted(sorted(g) for g in groups)


# --- sample cases from leetcode ---

def test_sample_mixed():
    got = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    expected = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    assert _normalize(got) == _normalize(expected)


def test_sample_empty_string():
    got = sol.groupAnagrams([""])
    assert _normalize(got) == _normalize([[""]])


def test_sample_single():
    got = sol.groupAnagrams(["a"])
    assert _normalize(got) == _normalize([["a"]])


# --- edge cases ---

def test_all_same_anagram():
    got = sol.groupAnagrams(["abc", "bca", "cab", "cba"])
    assert _normalize(got) == _normalize([["abc", "bca", "cab", "cba"]])


def test_no_anagrams():
    got = sol.groupAnagrams(["abc", "def", "ghi"])
    assert _normalize(got) == _normalize([["abc"], ["def"], ["ghi"]])


def test_duplicates_are_anagrams_of_each_other():
    got = sol.groupAnagrams(["a", "a", "b"])
    assert _normalize(got) == _normalize([["a", "a"], ["b"]])

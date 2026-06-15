from solution import Solution

sol = Solution()


def _is_valid_order(order: str, words: list, expected_letters: set) -> bool:
    """The alien order isn't unique; verify it's *some* valid topological order.

    - It must contain exactly the set of distinct letters appearing in words.
    - For every adjacent pair (w1, w2) in `words`, the first differing letter
      of w1 must come before that of w2 under `order`. If w2 is a strict prefix
      of w1, no valid order exists.
    """
    if set(order) != expected_letters:
        return False
    if len(order) != len(expected_letters):
        return False  # duplicates

    rank = {ch: i for i, ch in enumerate(order)}
    for w1, w2 in zip(words, words[1:]):
        diff_found = False
        for a, b in zip(w1, w2):
            if a != b:
                if rank[a] >= rank[b]:
                    return False
                diff_found = True
                break
        if not diff_found and len(w1) > len(w2):
            # w2 is a prefix of w1 -> invalid sort, no order should work
            return False
    return True


# --- sample cases from leetcode ---

def test_sample_1():
    words = ["wrt", "wrf", "er", "ett", "rftt"]
    expected_letters = set("wertf")
    result = sol.alienOrder(words)
    assert _is_valid_order(result, words, expected_letters)


def test_sample_2():
    words = ["z", "x"]
    result = sol.alienOrder(words)
    assert _is_valid_order(result, words, set("zx"))


def test_sample_3_cycle():
    # contradictory: z<x from pair 1, x<z from pair 2
    assert sol.alienOrder(["z", "x", "z"]) == ""


# --- edge cases ---

def test_single_word():
    # any permutation of distinct letters is valid
    result = sol.alienOrder(["abc"])
    assert _is_valid_order(result, ["abc"], set("abc"))


def test_invalid_prefix():
    # "abc" must come before "ab" in input -> impossible
    assert sol.alienOrder(["abc", "ab"]) == ""


def test_single_letter_repeated():
    result = sol.alienOrder(["a", "a", "a"])
    assert _is_valid_order(result, ["a", "a", "a"], {"a"})

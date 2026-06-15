from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    board = [
        ["o", "a", "a", "n"],
        ["e", "t", "a", "e"],
        ["i", "h", "k", "r"],
        ["i", "f", "l", "v"],
    ]
    words = ["oath", "pea", "eat", "rain"]
    assert sorted(sol.findWords(board, words)) == sorted(["eat", "oath"])


def test_sample_2_no_match():
    board = [
        ["a", "b"],
        ["c", "d"],
    ]
    words = ["abcb"]
    assert sorted(sol.findWords(board, words)) == []


# --- edge cases ---

def test_single_cell_match():
    board = [["a"]]
    words = ["a", "b"]
    assert sorted(sol.findWords(board, words)) == ["a"]


def test_no_cell_revisit():
    # "aaa" requires using the single 'a' three times — should not match.
    board = [
        ["a", "b"],
        ["c", "d"],
    ]
    words = ["aaa", "ab", "abdc", "abcd"]
    # 'ab' is reachable (0,0)->(0,1); 'abdc' is reachable (0,0)->(0,1)->(1,1)->(1,0).
    # 'abcd' is NOT a valid adjacent path; 'aaa' impossible.
    assert sorted(sol.findWords(board, words)) == sorted(["ab", "abdc"])

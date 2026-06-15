from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_classic_ladder():
    assert sol.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5


def test_sample_2_end_word_not_in_list():
    assert sol.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0


def test_sample_3_single_letter_words():
    assert sol.ladderLength("a", "c", ["a", "b", "c"]) == 2


# --- edge cases ---

def test_direct_neighbor_one_step():
    # "hot" -> "dot": adjacent in graph, sequence length is 2.
    assert sol.ladderLength("hot", "dot", ["dot", "lot"]) == 2


def test_empty_word_list():
    assert sol.ladderLength("hit", "cog", []) == 0


def test_no_valid_path_isolated_end():
    # endWord exists but is unreachable from beginWord through one-letter steps.
    assert sol.ladderLength("hit", "xyz", ["hot", "xyz"]) == 0

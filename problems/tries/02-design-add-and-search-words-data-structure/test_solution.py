from solution import WordDictionary


# --- sample case from leetcode ---

def test_sample_bad_dad_mad_sequence():
    wd = WordDictionary()
    wd.addWord("bad")
    wd.addWord("dad")
    wd.addWord("mad")
    assert wd.search("pad") is False
    assert wd.search("bad") is True
    assert wd.search(".ad") is True
    assert wd.search("b..") is True


# --- additional cases ---

def test_single_letter_with_wildcard():
    wd = WordDictionary()
    wd.addWord("a")
    assert wd.search("a") is True
    assert wd.search(".") is True
    assert wd.search("b") is False
    assert wd.search("..") is False


def test_all_wildcards_match_length():
    wd = WordDictionary()
    wd.addWord("cat")
    wd.addWord("dog")
    assert wd.search("...") is True
    assert wd.search("....") is False
    assert wd.search("..t") is True
    assert wd.search("..g") is True
    assert wd.search("..x") is False


def test_search_before_any_add():
    wd = WordDictionary()
    assert wd.search("a") is False
    assert wd.search(".") is False


def test_prefix_not_a_word():
    wd = WordDictionary()
    wd.addWord("apple")
    assert wd.search("app") is False
    assert wd.search("apple") is True
    assert wd.search("appl.") is True
    assert wd.search(".pple") is True
    assert wd.search(".....") is True
    assert wd.search("......") is False

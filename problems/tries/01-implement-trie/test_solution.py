from solution import Trie


# --- sample case from leetcode ---

def test_sample_apple_app_sequence():
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.startsWith("app") is True
    trie.insert("app")
    assert trie.search("app") is True


# --- additional cases ---

def test_single_char_word():
    trie = Trie()
    trie.insert("a")
    assert trie.search("a") is True
    assert trie.startsWith("a") is True
    assert trie.search("b") is False
    assert trie.startsWith("b") is False


def test_search_empty_after_inserts():
    trie = Trie()
    trie.insert("hello")
    trie.insert("help")
    assert trie.search("hel") is False
    assert trie.startsWith("hel") is True
    assert trie.search("hello") is True
    assert trie.search("help") is True
    assert trie.search("helping") is False


def test_prefix_is_not_inserted_word():
    trie = Trie()
    trie.insert("application")
    assert trie.search("app") is False
    assert trie.startsWith("app") is True
    assert trie.startsWith("application") is True
    assert trie.startsWith("applications") is False


def test_multiple_unrelated_words():
    trie = Trie()
    for w in ["car", "cat", "dog", "door"]:
        trie.insert(w)
    assert trie.search("car") is True
    assert trie.search("cat") is True
    assert trie.search("dog") is True
    assert trie.search("door") is True
    assert trie.search("ca") is False
    assert trie.startsWith("do") is True
    assert trie.startsWith("z") is False

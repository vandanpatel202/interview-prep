from solution import TimeMap


# --- sample cases from leetcode ---

def test_sample_1_leetcode_sequence():
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"


def test_sample_2_no_prior_timestamp():
    tm = TimeMap()
    tm.set("a", "x", 5)
    assert tm.get("a", 4) == ""


def test_sample_3_largest_prior_timestamp():
    tm = TimeMap()
    tm.set("k", "v1", 1)
    tm.set("k", "v2", 10)
    assert tm.get("k", 5) == "v1"


# --- edge cases ---

def test_missing_key_returns_empty():
    tm = TimeMap()
    assert tm.get("nope", 1) == ""


def test_multiple_keys_independent():
    tm = TimeMap()
    tm.set("a", "a1", 1)
    tm.set("b", "b1", 2)
    tm.set("a", "a2", 3)
    assert tm.get("a", 2) == "a1"
    assert tm.get("a", 3) == "a2"
    assert tm.get("b", 5) == "b1"
    assert tm.get("b", 1) == ""


def test_exact_timestamp_hit():
    tm = TimeMap()
    tm.set("x", "v", 100)
    assert tm.get("x", 100) == "v"

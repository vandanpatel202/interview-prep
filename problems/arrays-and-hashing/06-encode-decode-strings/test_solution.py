from solution import Codec


def _roundtrip(strs):
    c = Codec()
    return c.decode(c.encode(strs))


# --- sample cases ---

def test_sample_basic():
    assert _roundtrip(["lint", "code", "love", "you"]) == ["lint", "code", "love", "you"]


def test_sample_with_punctuation():
    assert _roundtrip(["we", "say", ":", "yes"]) == ["we", "say", ":", "yes"]


# --- edge cases ---

def test_empty_list():
    assert _roundtrip([]) == []


def test_list_with_empty_string():
    assert _roundtrip([""]) == [""]


def test_multiple_empty_strings():
    assert _roundtrip(["", "", ""]) == ["", "", ""]


def test_strings_with_digits():
    # The classic gotcha for length-prefix schemes
    assert _roundtrip(["12", "34#56", "789"]) == ["12", "34#56", "789"]


def test_strings_that_look_like_separator():
    assert _roundtrip(["#", "##", "a#b", ":"]) == ["#", "##", "a#b", ":"]


def test_long_string():
    s = "x" * 200
    assert _roundtrip([s, "y"]) == [s, "y"]

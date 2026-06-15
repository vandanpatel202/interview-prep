from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    tickets = [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]
    assert sol.findItinerary(tickets) == ["JFK", "MUC", "LHR", "SFO", "SJC"]


def test_sample_2_lexical_tie():
    tickets = [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"],
               ["ATL", "JFK"], ["ATL", "SFO"]]
    assert sol.findItinerary(tickets) == ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]


def test_sample_3():
    tickets = [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]
    assert sol.findItinerary(tickets) == ["JFK", "NRT", "JFK", "KUL"]


# --- edge cases ---

def test_single_ticket():
    assert sol.findItinerary([["JFK", "ATL"]]) == ["JFK", "ATL"]


def test_round_trip():
    tickets = [["JFK", "AAA"], ["AAA", "JFK"], ["JFK", "BBB"]]
    assert sol.findItinerary(tickets) == ["JFK", "AAA", "JFK", "BBB"]


def test_chain():
    tickets = [["JFK", "A"], ["A", "B"], ["B", "C"]] if False else \
              [["JFK", "AAA"], ["AAA", "BBB"], ["BBB", "CCC"]]
    assert sol.findItinerary(tickets) == ["JFK", "AAA", "BBB", "CCC"]

from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_stops_limit_forces_pricier_route():
    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    assert sol.findCheapestPrice(4, flights, 0, 3, 1) == 700


def test_sample_2_one_stop_allowed():
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert sol.findCheapestPrice(3, flights, 0, 2, 1) == 200


def test_sample_3_no_stops():
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert sol.findCheapestPrice(3, flights, 0, 2, 0) == 500


# --- edge cases ---

def test_unreachable():
    # no edge from src to dst, and no chain reaches it
    assert sol.findCheapestPrice(3, [[0, 1, 100]], 0, 2, 5) == -1


def test_direct_flight_under_zero_stops():
    assert sol.findCheapestPrice(2, [[0, 1, 50]], 0, 1, 0) == 50


def test_k_zero_no_direct_flight():
    # need at least one stop but k=0 forbids it
    assert sol.findCheapestPrice(3, [[0, 1, 100], [1, 2, 100]], 0, 2, 0) == -1

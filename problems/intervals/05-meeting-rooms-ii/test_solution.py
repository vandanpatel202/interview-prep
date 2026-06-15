from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1():
    assert sol.minMeetingRooms([[0, 30], [5, 10], [15, 20]]) == 2


def test_sample_2_disjoint():
    assert sol.minMeetingRooms([[7, 10], [2, 4]]) == 1


def test_sample_3_simultaneous_pair():
    assert sol.minMeetingRooms([[1, 5], [8, 9], [8, 9]]) == 2


# --- edge cases ---

def test_single_meeting():
    assert sol.minMeetingRooms([[1, 10]]) == 1


def test_touching_share_room():
    # touching (1..5 and 5..10) can share a single room
    assert sol.minMeetingRooms([[1, 5], [5, 10], [10, 15]]) == 1


def test_all_concurrent():
    assert sol.minMeetingRooms([[1, 10], [2, 9], [3, 8], [4, 7]]) == 4

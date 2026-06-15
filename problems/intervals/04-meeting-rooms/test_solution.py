from solution import Solution

sol = Solution()


# --- sample cases from leetcode ---

def test_sample_1_overlapping():
    assert sol.canAttendMeetings([[0, 30], [5, 10], [15, 20]]) is False


def test_sample_2_disjoint():
    assert sol.canAttendMeetings([[7, 10], [2, 4]]) is True


def test_sample_3_empty():
    assert sol.canAttendMeetings([]) is True


# --- edge cases ---

def test_single_meeting():
    assert sol.canAttendMeetings([[1, 5]]) is True


def test_touching_meetings_ok():
    # touching at a single point is allowed
    assert sol.canAttendMeetings([[1, 5], [5, 10]]) is True


def test_overlap_by_one():
    assert sol.canAttendMeetings([[1, 5], [4, 10]]) is False

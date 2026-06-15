from solution import Solution

sol = Solution()

INF = 2147483647


# --- sample cases from leetcode ---

def test_sample_1():
    rooms = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF],
    ]
    expected = [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4],
    ]
    sol.wallsAndGates(rooms)
    assert rooms == expected


def test_sample_2_single_wall():
    rooms = [[-1]]
    sol.wallsAndGates(rooms)
    assert rooms == [[-1]]


def test_sample_3_no_gate():
    rooms = [[INF, -1, INF]]
    sol.wallsAndGates(rooms)
    assert rooms == [[INF, -1, INF]]


# --- edge cases ---

def test_single_gate():
    rooms = [[0]]
    sol.wallsAndGates(rooms)
    assert rooms == [[0]]


def test_row_with_gate_at_one_end():
    rooms = [[0, INF, INF, INF]]
    sol.wallsAndGates(rooms)
    assert rooms == [[0, 1, 2, 3]]


def test_unreachable_room_behind_walls():
    rooms = [
        [0, -1, INF],
        [-1, -1, INF],
        [INF, INF, INF],
    ]
    # Top-right and bottom rows can still be reached around walls? Let's check:
    # (0,0)=0; (0,2) unreachable since (0,1)=-1 and (1,2) reachable via (2,2)->(2,1)->...
    # Actually (1,2) is INF, but (1,1)=-1 and (0,2)=INF. So path: 0,0 -> ??? blocked.
    # Just check the gate stays 0 and walls stay -1.
    sol.wallsAndGates(rooms)
    assert rooms[0][0] == 0
    assert rooms[0][1] == -1
    assert rooms[1][0] == -1
    assert rooms[1][1] == -1
    # All other cells are unreachable from the only gate (boxed in), remain INF.
    assert rooms[0][2] == INF
    assert rooms[1][2] == INF
    assert rooms[2][0] == INF
    assert rooms[2][1] == INF
    assert rooms[2][2] == INF

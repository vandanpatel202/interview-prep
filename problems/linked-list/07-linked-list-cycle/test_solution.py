from solution import Solution

from interview_prep.datastructures.linked_list import ListNode, from_list, to_list

sol = Solution()


def _attach_cycle(head, pos: int):
    """Make the tail point at the node at index `pos` (0-indexed). pos < 0 = no cycle."""
    if head is None or pos < 0:
        return head
    target = head
    for _ in range(pos):
        target = target.next
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = target
    return head


# --- sample cases from leetcode ---

def test_sample_1_has_cycle():
    head = _attach_cycle(from_list([3, 2, 0, -4]), 1)
    assert sol.hasCycle(head) is True


def test_sample_2_two_node_cycle():
    head = _attach_cycle(from_list([1, 2]), 0)
    assert sol.hasCycle(head) is True


def test_sample_3_no_cycle_single():
    head = from_list([1])
    assert sol.hasCycle(head) is False


# --- edge cases ---

def test_empty():
    assert sol.hasCycle(None) is False


def test_self_loop():
    head = from_list([7])
    head.next = head
    assert sol.hasCycle(head) is True


def test_long_no_cycle():
    head = from_list(list(range(50)))
    assert sol.hasCycle(head) is False

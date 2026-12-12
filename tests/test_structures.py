import pytest

from src.algopack.structures import PriorityQueue


@pytest.mark.parametrize("method", ["peek", "pop"])
def test_empty(method):
    queue = PriorityQueue()

    assert not queue
    assert len(queue) == 0

    with pytest.raises(IndexError):
        getattr(queue, method)()


def test_priority_and_fifo():
    queue = PriorityQueue()

    for item, priority in [("A", 3), ("B", 1), ("C", 1), ("D", 2)]:
        queue.push(item, priority)

    assert queue
    assert queue.peek() == queue.peek() == "B"
    assert len(queue) == 4
    assert queue.pop() == "B"

    queue.push("E", -1)

    assert [queue.pop() for _ in range(4)] == ["E", "C", "D", "A"]
    assert not queue

    queue.push("F", 0)
    assert queue.pop() == "F"

class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._counter = 0

    def push(self, item, priority: int) -> None:
        self._counter += 1
        entry = (priority, self._counter, item)
        self._heap.append(entry)
        self._sift_up(len(self._heap) - 1)

    def pop(self):
        if not self._heap:
            raise IndexError("Очередь с приоритетом пуста")

        item = self._heap[0][2]
        last = self._heap.pop()

        if self._heap:
            self._heap[0] = last
            self._sift_down(0)

        return item

    def peek(self):
        if not self:
            raise IndexError("Очередь с приоритетом пуста")

        return self._heap[0][2]

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:
        return bool(self._heap)

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._heap[parent] > self._heap[index]:
                self._heap[parent], self._heap[index] = (
                    self._heap[index],
                    self._heap[parent],
                )
                index = parent
            else:
                break

    def _sift_down(self, index: int) -> None:
        n = len(self._heap)

        while True:
            left_child = 2 * index + 1
            right_child = left_child + 1

            if left_child >= n:
                break

            smaller_child = left_child
            if right_child < n and self._heap[right_child] < self._heap[left_child]:
                smaller_child = right_child

            if self._heap[index] <= self._heap[smaller_child]:
                break

            self._heap[index], self._heap[smaller_child] = (
                self._heap[smaller_child],
                self._heap[index],
            )
            index = smaller_child


class Stack:
    def __init__(self):
        self._stack = []

    def push(self, item) -> None:
        self._stack.append(item)

    def pop(self):
        if not self._stack:
            raise IndexError("Пустой стек")
        return self._stack.pop()

    def peek(self):
        if not self._stack:
            raise IndexError("Пустой стек")
        return self._stack[-1]

    def __len__(self) -> int:
        return len(self._stack)


class Queue:
    def __init__(self):
        self._left_stack = Stack()
        self._right_stack = Stack()

    def push(self, item) -> None:
        self._left_stack.push(item)

    def pop(self):
        if self._right_stack:
            return self._right_stack.pop()
        else:
            while self._left_stack:
                total = self._left_stack.pop()
                self._right_stack.push(total)

            return self._right_stack.pop()

    def __len__(self) -> int:
        return len(self._left_stack) + len(self._right_stack)

    def peek(self):
        if not self._left_stack and not self._right_stack:
            raise IndexError("Пустая очередь")

        if not self._right_stack:
            while self._left_stack:
                total = self._left_stack.pop()
                self._right_stack.push(total)

        return self._right_stack.peek()

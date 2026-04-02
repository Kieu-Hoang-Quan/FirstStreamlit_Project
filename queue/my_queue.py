class my_queue:
    def __init__(self, capacity):
        self._capacity = capacity
        self._arr = [None] * capacity
        self._front = -1
        self._rear = -1
        self._size = 0

    def is_full(self) -> bool:
        return (self.rear + 1) % self.capacity == self.front

    def is_empty(self) -> bool:
        return self.front == -1

    def enqueue(self, item) -> None:
        if self.is_full():
            return False
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        self.arr[self.rear] = item
        return True

    def dqueue(self) -> None:
        if self.is_empty():
            raise  IndexError("Queue Underflow: ")
        data = self._arr[self.front]
        self._arr[self.front] = None
        if self._size == 1:
            self.front = -1
            self.rear = -1
        else:
            self._arr[self.front] = (self.front + 1) % self._capacity
        self._size -= 1
        return data


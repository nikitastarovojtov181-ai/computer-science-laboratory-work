class Deque:
    def __init__(self):
        self._capacity = 4
        self._data = [None] * self._capacity
        self._head = 0
        self._size = 0

    @property
    def capacity(self):
        return self._capacity

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def _grow(self):
        new_cap = self._capacity * 2
        new_data = [None] * new_cap
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self._capacity]
        self._data = new_data
        self._capacity = new_cap
        self._head = 0

    def push_back(self, item):
        if self._size == self._capacity:
            self._grow()
        idx = (self._head + self._size) % self._capacity
        self._data[idx] = item
        self._size += 1

    def push_front(self, item):
        if self._size == self._capacity:
            self._grow()
        self._head = (self._head - 1) % self._capacity
        self._data[self._head] = item
        self._size += 1

    def pop_back(self):
        if self.is_empty():
            raise IndexError("Дек пуст")
        self._size -= 1
        idx = (self._head + self._size) % self._capacity
        item = self._data[idx]
        self._data[idx] = None
        return item

    def pop_front(self):
        if self.is_empty():
            raise IndexError("Дек пуст")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return item

    def back(self):
        if self.is_empty():
            raise IndexError("Дек пуст")
        return self._data[(self._head + self._size - 1) % self._capacity]

    def front(self):
        if self.is_empty():
            raise IndexError("Дек пуст")
        return self._data[self._head]


if __name__ == '__main__':
    d = Deque()
    d.push_back(1)
    d.push_back(2)
    d.push_front(0)
    print(d.front())
    print(d.back())
    print(d.pop_back())
    print(d.pop_front())
    print(len(d))
    for x in range(10):
        d.push_back(x)
    print(len(d))
    print(d.capacity)

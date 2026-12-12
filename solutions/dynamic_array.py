class DynamicArray:
    def __init__(self):
        self._capacity = 4
        self._size = 0
        self._data = [None] * self._capacity

    @property
    def capacity(self):
        return self._capacity

    def append(self, item):
        if self._size == self._capacity:
            new_capacity = self._capacity * 2
            new_data = [None] * new_capacity
            for i in range(self._size):
                new_data[i] = self._data[i]
            self._data = new_data
            self._capacity = new_capacity

        self._data[self._size] = item
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("Массив пуст")
        self._size -= 1
        item = self._data[self._size]
        self._data[self._size] = None
        return item

    def __getitem__(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Индекс вне диапазона")
        return self._data[index]

    def __setitem__(self, index, value):
        if index < 0 or index >= self._size:
            raise IndexError("Индекс вне диапазона")
        self._data[index] = value

    def __len__(self):
        return self._size

if __name__ == '__main__':
    a = DynamicArray()
    print(a.capacity)
    for x in range(5):
        a.append(x * 10)
    print(len(a))
    print(a.capacity)
    print(a[4])
    a[1] = 99
    print(a[1])
    print(a.pop())
    print(len(a))
    print(a.capacity)

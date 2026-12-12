class PriorityQueue:
    def __init__(self):
        self.items = []

    def push(self, item, priority):
        self.items.append((priority, item))

    def _min_index(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        best = 0
        for i in range(1, len(self.items)):
            if self.items[i][0] < self.items[best][0]:
                best = i
        return best

    def peek(self):
        return self.items[self._min_index()][1]

    def pop(self):
        idx = self._min_index()
        return self.items.pop(idx)[1]

    def __len__(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

if __name__ == '__main__':
    er = PriorityQueue()
    er.push("порез пальца", 3)
    er.push("перелом", 2)
    er.push("остановка сердца", 1)
    er.push("ушиб", 3)
    print(er.peek())
    print(er.pop())
    print(er.pop())
    print(er.pop())
    print(len(er))

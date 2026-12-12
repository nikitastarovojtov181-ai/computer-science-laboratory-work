class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, item):
        self.items.append(item)
        if not self.mins or item <= self.mins[-1]:
            self.mins.append(item)
        else:
            self.mins.append(self.mins[-1])

    def pop(self):
        if not self.items:
            raise IndexError("Стек пуст")
        self.mins.pop()
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("Стек пуст")
        return self.items[-1]

    def get_min(self):
        if not self.mins:
            raise IndexError("Стек пуст")
        return self.mins[-1]

    def __len__(self):
        return len(self.items)

if __name__ == '__main__':
    s = MinStack()
    s.push(5)
    s.push(2)
    s.push(8)
    print(s.get_min())
    print(s.pop())
    print(s.get_min())
    print(s.pop())
    print(s.get_min())

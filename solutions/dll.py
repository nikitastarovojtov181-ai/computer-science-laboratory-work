class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data, prev=self.tail)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node

    def prepend(self, data):
        node = Node(data, next=self.head)
        if self.head:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node

    def delete(self, data):
        cur = self.head
        while cur:
            if cur.data == data:
                if cur.prev:
                    cur.prev.next = cur.next
                else:
                    self.head = cur.next

                if cur.next:
                    cur.next.prev = cur.prev
                else:
                    self.tail = cur.prev
                return
            cur = cur.next

    def to_list(self):
        res = []
        cur = self.head
        while cur:
            res.append(cur.data)
            cur = cur.next
        return res

    def to_list_reverse(self):
        res = []
        cur = self.tail
        while cur:
            res.append(cur.data)
            cur = cur.prev
        return res


if __name__ == '__main__':
    dll = DoublyLinkedList()
    dll.append(1)
    dll.append(2)
    dll.append(3)
    dll.prepend(0)
    print(dll.to_list())
    print(dll.to_list_reverse())
    dll.delete(2)
    print(dll.to_list())
    dll.delete(3)
    print(dll.to_list_reverse())

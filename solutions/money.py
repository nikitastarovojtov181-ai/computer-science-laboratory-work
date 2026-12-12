class Money:
    def __init__(self, rubles, kopecks=0):
        if rubles < 0 or kopecks < 0:
            raise ValueError("Сумма не может быть отрицательной")
        self._total = rubles * 100 + kopecks

    @property
    def rubles(self):
        return self._total // 100

    @property
    def kopecks(self):
        return self._total % 100

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(0, self._total + other._total)

    def __radd__(self, other):
        if other == 0:
            return Money(0, self._total)
        return self.__add__(other)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self._total < other._total:
            raise ValueError("Отрицательная сумма при вычитании")
        return Money(0, self._total - other._total)

    def __mul__(self, n):
        if type(n) is not int:
            raise TypeError("Множитель должен быть целым числом")
        if n < 0:
            raise ValueError("Множитель не может быть отрицательным")
        return Money(0, self._total * n)

    def __rmul__(self, n):
        return self.__mul__(n)

    def split(self, n):
        if type(n) is not int or n < 1:
            raise ValueError("Количество частей должно быть целым числом от 1")
        base = self._total // n
        rem = self._total % n
        result = []
        for i in range(n):
            if i < rem:
                result.append(Money(0, base + 1))
            else:
                result.append(Money(0, base))
        return result

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return self._total < other._total

    def __repr__(self):
        return f"Money({self.rubles}, {self.kopecks})"

    def __str__(self):
        return f"{self.rubles} руб. {self.kopecks:02d} коп."


if __name__ == '__main__':
    a = Money(10, 50)
    b = Money(2, 75)
    print(a + b)
    print(a - b)
    print(a * 3)
    print(3 * a)
    print(sum([a, b, Money(0, 75)]))
    print(Money(10).split(3))
    print(Money(1, 150))
    print(str(Money(5, 7)))
    print(Money(1, 0) == Money(0, 100))
    print(sorted([a, b]))
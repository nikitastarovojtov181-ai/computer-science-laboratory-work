import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Polygon:
    def __init__(self, points):
        points = list(points)
        if len(points) < 3:
            raise ValueError("У многоугольника должно быть минимум 3 вершины")
        self.points = []
        for p in points:
            self.points.append(Point(p.x, p.y))

    def perimeter(self):
        total = 0
        n = len(self.points)
        for i in range(n):
            a = self.points[i]
            b = self.points[(i + 1) % n]
            total += math.sqrt((b.x - a.x) ** 2 + (b.y - a.y) ** 2)
        return total

    def area(self):
        total = 0
        n = len(self.points)
        for i in range(n):
            a = self.points[i]
            b = self.points[(i + 1) % n]
            total += a.x * b.y - b.x * a.y
        return abs(total) / 2

    def move(self, dx, dy):
        for p in self.points:
            p.x += dx
            p.y += dy

    def bounding_box(self):
        xs = [p.x for p in self.points]
        ys = [p.y for p in self.points]
        return (min(xs), min(ys), max(xs), max(ys))

    def is_convex(self):
        has_pos = False
        has_neg = False
        n = len(self.points)
        for i in range(n):
            a = self.points[i]
            b = self.points[(i + 1) % n]
            c = self.points[(i + 2) % n]
            turn = (b.x - a.x) * (c.y - b.y) - (b.y - a.y) * (c.x - b.x)
            if turn > 1e-9:
                has_pos = True
            elif turn < -1e-9:
                has_neg = True
        return not (has_pos and has_neg)

    def __len__(self):
        return len(self.points)

    def __lt__(self, other):
        return self.area() < other.area()


if __name__ == '__main__':
    corner = Point(0, 0)
    square = Polygon([corner, Point(2, 0), Point(2, 2), Point(0, 2)])
    print(len(square))
    print(square.perimeter())
    print(square.area())
    print(square.is_convex())
    square.move(5, 5)
    print(square.bounding_box())
    print(corner.x)

    letter_g = Polygon([Point(0, 0), Point(2, 0), Point(2, 1),
                        Point(1, 1), Point(1, 2), Point(0, 2)])
    print(letter_g.area())
    print(letter_g.is_convex())
    print(letter_g < square)

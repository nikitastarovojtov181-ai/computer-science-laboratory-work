import math


class Vector:
    def __init__(self, x, y, z=0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __neg__(self):
        return Vector(-self.x, -self.y, -self.z)

    def __mul__(self, k):
        return Vector(self.x * k, self.y * k, self.z * k)

    def __rmul__(self, k):
        return self * k

    def __abs__(self):
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y and self.z == other.z

    def __repr__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Vector(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )

    def normalized(self):
        if abs(self) < 1e-9:
            raise ValueError("Нулевой вектор")
        return self * (1 / abs(self))

    def angle(self, other):
        if abs(self) < 1e-9 or abs(other) < 1e-9:
            raise ValueError("Нулевой вектор")
        cos_a = self.dot(other) / (abs(self) * abs(other))
        cos_a = max(-1.0, min(1.0, cos_a))
        return math.acos(cos_a)

    def is_orthogonal(self, other):
        return abs(self.dot(other)) < 1e-9

    def is_collinear(self, other):
        return abs(self.cross(other)) < 1e-9


def triangle_area(a, b, c):
    return 0.5 * abs((b - a).cross(c - a))


def volume(a, b, c):
    return abs(a.dot(b.cross(c)))


if __name__ == '__main__':
    a = Vector(1, 0, 0)
    b = Vector(0, 1, 0)
    print(a + b)
    print(a.dot(b))
    print(a.cross(b))
    print(abs(Vector(3, 4)))
    print(2 * Vector(1, 2, 3))
    print(a.is_orthogonal(b))
    print(Vector(1, 2, 3).is_collinear(Vector(-2, -4, -6)))
    print(round(a.angle(Vector(1, 1, 0)), 4))
    print(triangle_area(Vector(0, 0), Vector(4, 0), Vector(0, 3)))
    print(volume(Vector(1, 0, 0), Vector(0, 2, 0), Vector(0, 0, 3)))

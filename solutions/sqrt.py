def integer_square_root(n):
    if n < 0:
        raise ValueError("Аргумент не должен быть отрицательным")

    x = 0
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x

if __name__ == '__main__':
    print(integer_square_root(0))
    print(integer_square_root(4))
    print(integer_square_root(8))
    print(integer_square_root(10))
    print(integer_square_root(100))
    print(integer_square_root(10**12))
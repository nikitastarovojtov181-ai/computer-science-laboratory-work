def double_factorial(n):
    res = 1
    while n > 1:
        res *= n
        n -= 2
    return res

if __name__ == '__main__':
    print(double_factorial(5))
    print(double_factorial(8))
    print(double_factorial(0))
    print(double_factorial(1))

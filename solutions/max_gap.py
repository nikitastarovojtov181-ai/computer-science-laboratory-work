def max_gap(numbers):
    if len(numbers) < 2:
        return 0
    numbers.sort()

    gaps = [numbers[i+1] - numbers[i] for i in range(len(numbers) - 1)]
    return max(gaps)

    if __name__ == '__main__':
        print(max_gap([13, 10, 5, 2, 9]))
        print(max_gap([-3, -27, -4, -2]))
        print(max_gap([-54, 37, 0, 64, 640, 0, -15]))
def count_bits(x):
    return bin(x).count('1')

def sort_by_bits(numbers):
    numbers.sort()
    numbers.sort(key = count_bits)
    return numbers

if __name__ == '__main__':
    print(sort_by_bits([7, 6, 15, 8]))
    print(sort_by_bits([3, 8, 3, 6, 5, 7, 9, 1]))
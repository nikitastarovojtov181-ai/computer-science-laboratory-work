def count_positives_sum_negatives(numbers):
    if not numbers:
        return []

    pos_count = 0
    neg_sum = 0
    for x in numbers:
        if x > 0:
            pos_count += 1
        elif x < 0:
            neg_sum += x
    return [pos_count, neg_sum]

if __name__ == '__main__':
    print(count_positives_sum_negatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14]))
    print(count_positives_sum_negatives([0, 0, 0]))
    print(count_positives_sum_negatives([]))

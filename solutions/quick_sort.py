def quick_sort(arr):
    if len(arr) <= 1:
        return arr[:]

    opora = arr[len(arr) // 2]

    left = [x for x in arr if x < opora]
    right = [x for x in arr if x > opora]
    mid = [x for x in arr if x == opora]

    return quick_sort(left) + mid + quick_sort(right)


if __name__ == '__main__':
    print(quick_sort([4, 2, 7, 1, 3, 5]))
    print(quick_sort([7, 3, 3, 4, 1]))
    print(quick_sort([]))
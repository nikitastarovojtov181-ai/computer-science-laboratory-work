def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        j = i
        while j > 0 and arr[j - 1] > arr[j]:
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j = j - 1
    return arr
    
if __name__ == '__main__':
    print(insertion_sort([4, 2, 7, 1, 3, 5]))
    print(insertion_sort([7, 3, 3, 4, 1]))
    print(insertion_sort([]))
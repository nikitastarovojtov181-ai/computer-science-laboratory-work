def filter_numbers(items):
    res = []
    for x in items:
        if type(x) is int:
            res.append(x)
    return res

if __name__ == '__main__':
    print(filter_numbers([1, 2, "a", "b"]))
    print(filter_numbers([1, "a", "b", 0, 15]))
    print(filter_numbers([1, 2, "aasf", "1", "123", 123]))

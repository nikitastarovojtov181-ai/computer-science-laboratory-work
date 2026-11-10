def unique_in_order(sequence):
    result = []

    for item in sequence:
        if not result or item != result[-1]:
            result.append(item)

    return result

if __name__ == "__main__":
    print(unique_in_order("AAAABBBCCDAABBB"))
    print(unique_in_order("ABBCcAD"))
    print(unique_in_order([1, 2, 2, 3, 3]))
    print(unique_in_order(""))

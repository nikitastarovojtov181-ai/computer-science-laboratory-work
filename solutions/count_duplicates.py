from collections import defaultdict

def count_duplicates(text):
    counts = defaultdict(int)
    for ch in text.lower():
        counts[ch] += 1

    res = 0
    for count in counts.values():
        if count > 1:
            res += 1
    return res

if __name__ == '__main__':
    print(count_duplicates("abcde"))
    print(count_duplicates("aabbcde"))
    print(count_duplicates("aabBcde"))
    print(count_duplicates("indivisibility"))
    print(count_duplicates("aA11"))

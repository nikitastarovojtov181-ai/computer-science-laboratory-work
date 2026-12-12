def digital_root(n):
    while n >= 10:
        s = 0
        for ch in str(n):
            s += int(ch)
        n = s
    return n

if __name__ == '__main__':
    print(digital_root(16))
    print(digital_root(942))
    print(digital_root(132189))
    print(digital_root(493193))

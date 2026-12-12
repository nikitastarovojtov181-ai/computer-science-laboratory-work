def n_queens(n):
    cols = []

    def backtrack(row):
        if row == n:
            return 1
        count = 0
        for col in range(n):
            ok = True
            for r in range(row):
                if cols[r] == col or abs(cols[r] - col) == row - r:
                    ok = False
                    break
            if ok:
                cols.append(col)
                count += backtrack(row + 1)
                cols.pop()
        return count

    return backtrack(0)

if __name__ == '__main__':
    print(n_queens(1))
    print(n_queens(2))
    print(n_queens(3))
    print(n_queens(4))
    print(n_queens(8))

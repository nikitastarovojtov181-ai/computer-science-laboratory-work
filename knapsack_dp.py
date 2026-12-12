def knapsack_dp(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        for w in range(capacity, weight - 1, -1):
            if dp[w - weight] + value > dp[w]:
                dp[w] = dp[w - weight] + value
    return dp[capacity]

if __name__ == '__main__':
    print(knapsack_dp([(2, 20), (3, 15), (5, 30), (1, 25), (4, 10)], 7))
    print(knapsack_dp([(6, 10), (5, 9), (5, 8)], 10))
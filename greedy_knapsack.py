def greedy_knapsack(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[1], reverse=True)
    total_weight = 0
    total_value = 0
    for weight, value in sorted_items:
        if total_weight + weight <= capacity:
            total_weight += weight
            total_value += value
    return total_value

if __name__ == '__main__':
    print(greedy_knapsack([(2, 10), (3, 15), (5, 30)], 5))
    print(greedy_knapsack([(6, 10), (5, 9), (5, 8)], 10))

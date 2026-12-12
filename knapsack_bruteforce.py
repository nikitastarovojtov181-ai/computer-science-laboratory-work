from itertools import product

def knapsack_bruteforce(items, capacity):
    best_value = 0
    for mask in product([0, 1], repeat=len(items)):
        total_weight = 0
        total_value = 0
        for i in range(len(items)):
            if mask[i] == 1:
                total_weight += items[i][0]
                total_value += items[i][1]
        if total_weight <= capacity and total_value > best_value:
            best_value = total_value
    return best_value

if __name__ == '__main__':
    print(knapsack_bruteforce([(2, 10), (3, 15), (5, 30)], 5))
    print(knapsack_bruteforce([(2, 20), (3, 15), (5, 30), (1, 25), (4, 10)], 7))

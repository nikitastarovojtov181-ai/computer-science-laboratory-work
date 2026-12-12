def best_deal(prices):
    if not prices:
        return 0
    min_price = prices[0]
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > best:
            best = price - min_price
    return best

if __name__ == '__main__':
    print(best_deal([7, 1, 5, 3, 6, 4]))
    print(best_deal([7, 6, 4, 3, 1]))
    print(best_deal([1, 2, 3, 4, 5]))

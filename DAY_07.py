
# DAY 07 - DSA

# PROBLEM 1: TWO SUM
# Find all pairs of indices whose values add up to target.

def two_sums(numbers, target):
    seen = {}
    pairs = []

    for index, value in enumerate(numbers):
        complement = target - value

        if complement in seen:
            pairs.append([seen[complement], index])

        seen[value] = index

    return pairs


result = two_sums([10, 4, 16, 7, 3, 12], 19)
print("Two Sum:", result)


# PROBLEM 2: BEST TIME TO BUY AND SELL STOCK
# Find maximum profit from one buy and one sell.

def max_profit(prices):
    min_price = prices[0]
    max_profit = 0

    for price in prices:

        if price < min_price:
            min_price = price

        current_profit = price - min_price

        if current_profit > max_profit:
            max_profit = current_profit

    return max_profit


result = max_profit([8, 3, 10, 2, 12])
print("Maximum Profit:", result)

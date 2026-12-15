
# Prefix Sum

# Task 1: Single range sum
nums = [2, 4, 6, 8, 10, 12]

prefix = []
total = 0

for num in nums:
    total += num
    prefix.append(total)

left = 1
right = 4

result = prefix[right] - prefix[left - 1]
print(result)


# Task 2: Multiple range queries
nums = [2, 4, 1, 7, 3, 6, 5]
queries = [(1, 3), (0, 4), (2, 5), (3, 6)]

prefix = []
total = 0

for num in nums:
    total += num
    prefix.append(total)

for query in queries:
    left = query[0]
    right = query[1]

    if left == 0:
        result = prefix[right]
    else:
        result = prefix[right] - prefix[left - 1]

    print(result)


# Task 3: Independent practice
nums = [5, 3, 8, 2, 6, 4, 7]
queries = [(0, 3), (2, 5), (1, 6), (3, 4)]

prefix = []
total = 0

for num in nums:
    total += num
    prefix.append(total)

for query in queries:
    left = query[0]
    right = query[1]

    if left == 0:
        result = prefix[right]
    else:
        result = prefix[right] - prefix[left - 1]

    print(result)

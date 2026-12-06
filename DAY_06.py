
# DAY 06 - Hash Maps and Frequency Counting

# 1. Find distinct elements

numbers = [1, 2, 2, 3, 4, 4, 5, 1, 6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Distinct elements:", len(frequency))


# 2. Find duplicate elements

numbers = [1, 2, 3, 2, 4, 5, 3, 6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

for key, values in frequency.items():
    if values > 1:
        print(key)

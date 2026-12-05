
# DSA DAY 05 - HASHING PRACTICE

# 1. Frequency Counting

numbers = [4, 5, 4, 6, 5, 4, 7, 6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

for key, values in frequency.items():
    print(f"Number {key} appears {values} times")


# 2. Find Duplicate Numbers

numbers = [2, 4, 3, 2, 5, 4, 6, 2]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

for key, values in frequency.items():
    if values > 1:
        print(key)


# 3. First Non-Repeating Number

numbers = [4, 5, 4, 6, 5, 7, 6]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

for num in numbers:
    if frequency[num] == 1:
        print(num)
        break


# 4. Find Common Elements

list1 = [1, 3, 5, 7, 9]
list2 = [2, 3, 6, 7, 10]

common = {}

for num in list1:
    if num in common:
        common[num] += 1
    else:
        common[num] = 1

for num in list2:
    if num in common:
        print(num)

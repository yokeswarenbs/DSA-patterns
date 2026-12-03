
# ==========================================
# DSA DAY 03 - ARRAYS
# ==========================================


# PROBLEM 1: Count Occurrences

numbers = [2, 5, 2, 8, 2, 9, 5, 2]
target = 2
count = 0

for i in range(len(numbers)):
    if numbers[i] == target:
        count += 1

print(f"{target} appears {count} times")


# ==========================================
# PROBLEM 2: Find Missing Number

numbers = [1, 2, 3, 4, 6]

for i in range(len(numbers) - 1):
    if numbers[i] + 1 != numbers[i + 1]:
        print("Missing number:", numbers[i] + 1)


# ==========================================
# PROBLEM 3: Find Duplicate Elements

numbers = [1, 3, 4, 2, 3, 5, 1]

for i in range(len(numbers) - 1):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]:
            print("Duplicate:", numbers[i])


# ==========================================
# PROBLEM 4: Find Pairs With Given Sum

numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])


# ==========================================
# PROBLEM 5: Check Palindrome Array

numbers = [1, 2, 3, 2, 1]

for i in range(len(numbers) // 2):
    if numbers[i] != numbers[len(numbers) - 1 - i]:
        print("Not Palindrome")
        break
else:
    print("Palindrome")

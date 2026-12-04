
# DAY 04 - FREQUENCY COUNTING

numbers = [1, 2, 3, 2, 4, 1, 2]


# EXERCISE 1: Count a specific number (2)

count = 0

for i in range(len(numbers)):
    if numbers[i] == 2:
        count += 1

print("Exercise 1:")
print(f"2 appeared {count} times")


# EXERCISE 2: Frequency counting using nested loops

seen = []

print("\nExercise 2:")

for i in range(len(numbers)):
    if numbers[i] not in seen:
        seen.append(numbers[i])

        count = 0

        for j in range(len(numbers)):
            if numbers[i] == numbers[j]:
                count += 1

        print(f"{numbers[i]} appeared {count} times")

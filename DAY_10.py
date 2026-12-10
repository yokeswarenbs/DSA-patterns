
# Day 10 - DSA
# Topic: Two Pointers
# Problem: Remove Duplicates from Sorted Array

def remove_duplicates(numbers):
    if not numbers:
        return 0

    left = 0
    right = 1

    while right < len(numbers):
        if numbers[left] != numbers[right]:
            left += 1
            numbers[left] = numbers[right]

        right += 1

    return left + 1


numbers = [1, 1, 2, 2, 3, 3, 4, 5, 5]

k = remove_duplicates(numbers)

print("Unique Count:", k)
print("Unique Elements:", numbers[:k])

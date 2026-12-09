
# DAY 09 - DSA: Two Pointers

# 1. Reverse a List

numbers = [1, 2, 3, 4, 5]

left = 0
right = len(numbers) - 1

while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]

    left += 1
    right -= 1

print("Reversed List:", numbers)


# 2. Check Palindrome

word = "madam"

left = 0
right = len(word) - 1

while left < right:
    if word[left] != word[right]:
        print("Not a Palindrome")
        break

    left += 1
    right -= 1
else:
    print("Palindrome")


# 3. Two Sum in a Sorted Array

numbers = [1, 3, 4, 5, 7, 9, 11, 13]
target = 14

left = 0
right = len(numbers) - 1

pairs = []

while left < right:
    current_sum = numbers[left] + numbers[right]

    if current_sum == target:
        pairs.append((numbers[left], numbers[right]))

        left += 1
        right -= 1

    elif current_sum < target:
        left += 1

    else:
        right -= 1

print("Target:", target)
print("Matching Pairs:", pairs)

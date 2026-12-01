
# DSA DAY 02 - ARRAYS

# Problem 01: Find the Smallest Element

numbers = [12, 45, 7, 89, 23, 56]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest element:", smallest)


# Problem 02: Find the Second Smallest Element

numbers = [12, 45, 7, 89, 23, 56, 10]

smallest = numbers[0]
second_smallest = float('inf')

for num in numbers:
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num < second_smallest:
        second_smallest = num

print("Second smallest element:", second_smallest)


# Problem 03: Reverse an Array Using Two Pointers

numbers = [15, 25, 35, 45, 55, 65]

left = 0
right = len(numbers) - 1

while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]

    left += 1
    right -= 1

print("Reversed array:", numbers)

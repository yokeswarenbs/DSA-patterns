
# ==========================================
# DSA LEARNING - DAY 01
# Topic: Arrays / Python Lists
# Date: 30 November 2026
# ==========================================

# 1. Creating and Printing an Array
numbers = [10, 20, 30, 40, 50]
print("Array:", numbers)


# 2. Accessing Elements Using Indexing
print("First element:", numbers[0])
print("Third element:", numbers[2])
print("Last element:", numbers[4])


# 3. Updating an Element
numbers[1] = 25
print("After updating:", numbers)


# 4. Adding an Element Using append()
numbers.append(60)
print("After adding:", numbers)


# 5. Removing an Element Using remove()
numbers.remove(40)
print("After removing:", numbers)


# 6. Searching for an Element
if 30 in numbers:
    print("Element found")
else:
    print("Element not found")


# 7. Finding the Largest Element
numbers = [12, 45, 7, 89, 23, 56]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest element:", largest)


# 8. Finding the Smallest Element
numbers = [12, 45, 7, 89, 23, 56]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest element:", smallest)


# 9. Finding the Second Largest Element
# Practised with VS Code guidance.
# Revisit later and solve independently.

numbers = [12, 45, 7, 89, 23, 56]

largest = numbers[0]
second_largest = numbers[0]

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest element:", second_largest)


# ==========================================
# END OF DAY 01
# ==========================================

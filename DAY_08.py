
# DAY 08 - DSA
# STRING TRAVERSAL AND FREQUENCY COUNTING

# 1. String Traversal
word = "programming"

for char in word:
    print(char)


# 2. Count Vowels
word = "programming is interesting"
vowels = ['a', 'e', 'i', 'o', 'u']
count = 0

for char in word:
    if char in vowels:
        count += 1

print("Vowels:", count)


# 3. Character Frequency
word = "programming"
frequency = {}

for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print("Frequency:", frequency)


# 4. Dynamic Dictionary Counting
numbers = [4, 5, 4, 6, 5, 4, 7, 6]
frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Number Frequency:", frequency)


# 5. First Non-Repeating Character
word = "swiss"
frequency = {}

for char in word:
    frequency[char] = frequency.get(char, 0) + 1

for char in word:
    if frequency[char] == 1:
        print("First Non-Repeating:", char)
        break


# 6. First Repeating Character
word = "programming"
seen = set()

for char in word:
    if char in seen:
        print("First Repeating:", char)
        break
    seen.add(char)

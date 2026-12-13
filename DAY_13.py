
# Day 13 - DSA Practice

# 1. Two Sum - LeetCode 1
nums = [2, 7, 11, 15]
target = 9
seen = {}

for index, num in enumerate(nums):
    complement = target - num

    if complement in seen:
        print([seen[complement], index])
        break
    else:
        seen[num] = index


# 2. Contains Duplicate - LeetCode 217
def containsDuplicate(nums):
    seen = {}

    for num in nums:
        if num in seen:
            return True
        else:
            seen[num] = 1

    return False

print(containsDuplicate([1, 2, 3, 1]))


# 3. Valid Anagram - LeetCode 242
def anagram(s, t):
    seen = {}
    loop = {}

    for char in s:
        if char in seen:
            seen[char] += 1
        else:
            seen[char] = 1

    for char in t:
        if char in loop:
            loop[char] += 1
        else:
            loop[char] = 1

    return seen == loop

print(anagram("anagram", "nagaram"))


# 4. Two Sum - Find All Pairs
nums = [1, 5, 3, 7, 2, 8]
target = 10
seen = {}

for index, num in enumerate(nums):
    complement = target - num

    if complement in seen:
        print([seen[complement], index])

    seen[num] = index


# 5. First Repeating Element
nums = [4, 7, 2, 9, 7, 4, 5]
seen = {}

for num in nums:
    if num in seen:
        print(num)
        break
    else:
        seen[num] = 1


# Day 11 - DSA Practice

# 1. Valid Anagram - LeetCode 242
def isAnagram(s, t):
    seen = {}
    loop = {}

    for char in s:
        seen[char] = seen.get(char, 0) + 1

    for char in t:
        loop[char] = loop.get(char, 0) + 1

    return seen == loop


# 2. First Unique Character - LeetCode 387
def firstUniqChar(word):
    seen = {}

    for char in word:
        seen[char] = seen.get(char, 0) + 1

    for index, char in enumerate(word):
        if seen[char] == 1:
            return index

    return -1


# 3. Contains Duplicate - LeetCode 217
def containsDuplicate(nums):
    seen = {}

    for num in nums:
        if num in seen:
            return True
        seen[num] = 1

    return False


# 4. Two Sum - LeetCode 1
def twoSum(nums, target):
    seen = {}

    for index, value in enumerate(nums):
        complement = target - value

        if complement in seen:
            return [seen[complement], index]

        seen[value] = index

    return []


# 5. Ransom Note - LeetCode 383
def canConstruct(ransomNote, magazine):
    seen = {}
    loop = {}

    for char in magazine:
        seen[char] = seen.get(char, 0) + 1

    for char in ransomNote:
        loop[char] = loop.get(char, 0) + 1

    for key, value in loop.items():
        if key not in seen or value > seen[key]:
            return False

    return True


# 6. Isomorphic Strings - LeetCode 205
def isIsomorphic(s, t):
    seen = {}
    reverse = {}

    for i in range(len(s)):
        if s[i] in seen:
            if seen[s[i]] != t[i]:
                return False
        else:
            seen[s[i]] = t[i]

        if t[i] in reverse:
            if reverse[t[i]] != s[i]:
                return False
        else:
            reverse[t[i]] = s[i]

    return True


# 7. Intersection of Two Arrays II - LeetCode 350
def intersect(nums1, nums2):
    seen = {}
    result = []

    for num in nums1:
        seen[num] = seen.get(num, 0) + 1

    for num in nums2:
        if num in seen and seen[num] > 0:
            result.append(num)
            seen[num] -= 1

    return result

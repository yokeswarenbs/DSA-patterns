
# Day 14 - Prefix Sum

# Mission 1: Running Sum

nums = [2, 5, 1, 3]

total = 0
result = []

for num in nums:
    total += num
    result.append(total)

print(result)


# Mission 2: Running Sum Function

def running_sum(nums):
    total = 0
    result = []

    for num in nums:
        total += num
        result.append(total)

    return result

print(running_sum([1, 3, 5, 2]))


# Mission 3: Prefix Sum Practice

def run_sum(nums):
    total = 0
    result = []

    for num in nums:
        total += num
        result.append(total)

    return result

print(run_sum([2, 4, 6, 8, 10]))


# Mission 4: Prefix Sum at Target Index

def run_sum(nums, target):
    total = 0

    for index, num in enumerate(nums):
        if index <= target:
            total += num

    return total

print(run_sum([3, 5, 2, 6, 4], 2))


# LeetCode 1480 - Running Sum of 1D Array

def runningSum(nums):
    total = 0
    result = []

    for num in nums:
        total += num
        result.append(total)

    return result

print(runningSum([1, 2, 3, 4]))

# Day 28 - Monotonic Stack

# 1. Increasing Monotonic Stack

nums = [3, 5, 2, 7]
stack = []

for num in nums:
    while stack and stack[-1] > num:
        stack.pop()

    stack.append(num)

print(stack)  # [2, 7]


# 2. Next Greater Element

nums = [4, 5, 2, 10]
stack = []
result = [-1] * len(nums)

for i in range(len(nums) - 1, -1, -1):
    current = nums[i]

    while stack and stack[-1] <= current:
        stack.pop()

    if stack:
        result[i] = stack[-1]

    stack.append(current)

print(result)  # [5, 10, 10, -1]


# 3. Independent NGE Practice

nums = [6, 3, 8, 2, 7, 9]
stack = []
result = [-1] * len(nums)

for i in range(len(nums) - 1, -1, -1):
    current = nums[i]

    while stack and stack[-1] <= current:
        stack.pop()

    if stack:
        result[i] = stack[-1]

    stack.append(current)

print(result)  # [8, 8, 9, 7, 9, -1]
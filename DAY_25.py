```python
# Day 25 - Monotonic Stack


# 1. Next Smaller Element
def nextSmaller(nums):
    stack = []
    result = [-1] * len(nums)

    for i in range(len(nums) - 1, -1, -1):
        current = nums[i]

        while stack and stack[-1] >= current:
            stack.pop()

        if stack:
            result[i] = stack[-1]

        stack.append(current)

    return result


print(nextSmaller([4, 8, 2, 6, 3]))


# 2. Daily Temperatures
def large(nums):
    stack = []
    result = [0] * len(nums)

    for i in range(len(nums) - 1, -1, -1):
        current = nums[i]

        while stack and nums[stack[-1]] <= current:
            stack.pop()

        if stack:
            result[i] = stack[-1] - i

        stack.append(i)

    return result


print(large([73, 74, 75, 71, 69, 72, 76, 73]))


# 3. Stock Span
def stockSpan(nums):
    stack = []
    result = [0] * len(nums)

    for i in range(len(nums)):
        current = nums[i]

        while stack and nums[stack[-1]] <= current:
            stack.pop()

        if not stack:
            result[i] = i + 1
        else:
            result[i] = i - stack[-1]

        stack.append(i)

    return result


print(stockSpan([100, 80, 60, 70, 60, 75]))
```
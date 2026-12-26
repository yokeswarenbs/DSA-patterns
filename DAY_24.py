
# Day 24 - Stack

# 1. Valid Parentheses

def isValid(s):
    stack = []
    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for char in s:
        if char in "({[":
            stack.append(char)
        else:
            if not stack:
                return False

            if stack[-1] == pairs[char]:
                stack.pop()
            else:
                return False

    return len(stack) == 0


print(isValid("({[]})"))  # True
print(isValid("([)]"))    # False
print(isValid("((("))     # False
print(isValid("{[]}"))    # True


# 2. Next Greater Element

def nextGreater(nums):
    stack = []
    result = [-1] * len(nums)

    for i in range(len(nums) - 1, -1, -1):
        current = nums[i]

        while stack and stack[-1] <= current:
            stack.pop()

        if stack:
            result[i] = stack[-1]

        stack.append(current)

    return result


print(nextGreater([4, 5, 2, 10, 8]))
# [5, 10, 10, -1, -1]

print(nextGreater([3, 1, 4, 2, 5]))
# [4, 4, 5, 5, -1]

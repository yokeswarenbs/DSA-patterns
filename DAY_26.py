# Day 26 - Stack Basics

# 1. Reverse String
def reverseString(s):
    stack = []
    result = ""

    for char in s:
        stack.append(char)

    while stack:
        result += stack.pop()

    return result

print(reverseString("PYTHON"))


# 2. Valid Parentheses
def isValid(s):
    stack = []

    pairs = {
        "]": "[",
        ")": "(",
        "}": "{"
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

print(isValid("({[]})"))
print(isValid("([)]"))


# 3. Remove Adjacent Duplicates
def remove(s):
    stack = []

    for char in s:
        if not stack or stack[-1] != char:
            stack.append(char)
        else:
            stack.pop()

    return "".join(stack)

print(remove("abbaca"))


# 4. Backspace String
def backspace(s):
    stack = []

    for char in s:
        if char != "#":
            stack.append(char)
        else:
            if stack:
                stack.pop()

    return "".join(stack)

print(backspace("xy##z"))
print(backspace("ab#c"))
print(backspace("a##b"))
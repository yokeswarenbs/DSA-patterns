# Day 29 - Stack Problems


# 1. Remove Adjacent Duplicates
def remove_duplicates(s):
    stack = []

    for current in s:
        if stack and stack[-1] == current:
            stack.pop()
        else:
            stack.append(current)

    return "".join(stack)


print(remove_duplicates("abbaca"))


# 2. Make The String Great
def make_good(s):
    stack = []

    for current in s:
        if (stack and
            current.lower() == stack[-1].lower() and
            current.isupper() != stack[-1].isupper()):

            stack.pop()
        else:
            stack.append(current)

    return "".join(stack)


print(make_good("leEeetcode"))


# 3. Valid Parentheses
def valid_parentheses(s):
    stack = []

    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for i in s:
        if i in "({[":
            stack.append(i)
        else:
            if not stack:
                return False

            elif stack[-1] == pairs[i]:
                stack.pop()

            else:
                return False

    return len(stack) == 0


print(valid_parentheses("()[]{}"))


# 4. Next Greater Element
def next_greater(s):
    stack = []
    result = [-1] * len(s)

    for i in range(len(s) - 1, -1, -1):
        current = s[i]

        while stack and stack[-1] <= current:
            stack.pop()

        if stack:
            result[i] = stack[-1]

        stack.append(current)

    return result


print(next_greater([4, 5, 2, 10, 8]))
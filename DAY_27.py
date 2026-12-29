# Day 27 - Make The String Great

def new(s):
    stack = []

    for i in s:
        if stack and i.lower() == stack[-1].lower() and i.isupper() != stack[-1].isupper():
            stack.pop()
        else:
            stack.append(i)

    return "".join(stack)


print(new("leEeetcode"))
print(new("abBAcC"))
print(new("s"))
print(new("abAB"))



#  Baseball Game

def new(operations):
    stack = []

    for i in operations:
        if i.lstrip("-").isdigit():
            stack.append(int(i))

        elif i == "C":
            stack.pop()

        elif i == "D":
            stack.append(stack[-1] * 2)

        elif i == "+":
            stack.append(stack[-1] + stack[-2])

    return sum(stack)


print(new(["5", "2", "C", "D", "+"]))

# Challenge 1: Two Pointers - Pair Sum

nums = [3, 5, 7, 9, 11, 13, 15, 17]
target = 20

left = 0
right = len(nums) - 1

while left <= right:
    total = nums[left] + nums[right]

    if total == target:
        print(nums[left], nums[right])
        left += 1
        right -= 1

    elif total < target:
        left += 1

    else:
        right -= 1


# Challenge 2: Two Pointers - Palindrome

word = "levelup"

left = 0
right = len(word) - 1

while left < right:
    if word[left] != word[right]:
        print("Not Palindrome")
        break

    else:
        left += 1
        right -= 1

else:
    print("Palindrome")

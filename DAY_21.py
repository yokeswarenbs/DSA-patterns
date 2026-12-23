
# Task 1: Variable-size Sliding Window

nums = [1, 2, 3, 4, 5]
target = 8

left = 0
current_sum = 0
min_length = float("inf")

for right in range(len(nums)):
    current_sum += nums[right]

    while current_sum >= target:
        min_length = min(min_length, right - left + 1)
        current_sum -= nums[left]
        left += 1

print(0 if min_length == float("inf") else min_length)


# Task 2: LeetCode 209 - Minimum Size Subarray Sum

nums = [2, 3, 1, 2, 4, 3]
target = 7

left = 0
total = 0
length = float("inf")

for right in range(len(nums)):
    total += nums[right]

    while total >= target:
        length = min(length, right - left + 1)
        total -= nums[left]
        left += 1

if length == float("inf"):
    print(0)
else:
    print(length)

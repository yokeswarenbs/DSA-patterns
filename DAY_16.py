
# QUESTION 1: Prefix Sum

nums = [3, 5, 2, 7, 4, 6]
queries = [[0, 3], [1, 4], [2, 5], [3, 5]]

result = []
total = 0

for num in nums:
    total += num
    result.append(total)

for left, right in queries:
    if left == 0:
        answer = result[right]
    else:
        answer = result[right] - result[left - 1]

    print(answer)


# QUESTION 2: Binary Search - Target Found

nums = [2, 4, 6, 8, 10, 12, 14]
target = 10

left = 0
right = len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        print(mid)
        break
    elif nums[mid] > target:
        right = mid - 1
    else:
        left = mid + 1


# QUESTION 3: Binary Search - Second Dataset

nums = [3, 7, 11, 15, 19, 23, 27, 31, 35]
target = 23

left = 0
right = len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        print(mid)
        break
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1


# QUESTION 4: Binary Search - Target Not Found

nums = [3, 7, 11, 15, 19, 23, 27, 31, 35]
target = 18

left = 0
right = len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        print(mid)
        break
    elif nums[mid] > target:
        right = mid - 1
    else:
        left = mid + 1
else:
    print(-1)

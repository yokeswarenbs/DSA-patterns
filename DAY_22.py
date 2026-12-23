# First occurrence
def first(nums, target):
    left = 0
    right = len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid
            right = mid - 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


# Last occurrence
def last(nums, target):
    left = 0
    right = len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid
            left = mid + 1
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


# Count occurrences
def count(nums, target):
    start = first(nums, target)
    end = last(nums, target)

    if start == -1:
        return 0

    return end - start + 1


# Search insert position
def search_insert(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left


nums = [1, 2, 2, 2, 3, 4, 5]

print(first(nums, 2))
print(last(nums, 2))
print(count(nums, 2))
print(search_insert([1, 3, 5, 6], 4))
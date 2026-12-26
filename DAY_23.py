def first(nums, target):
    left, right = 0, len(nums) - 1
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


def last(nums, target):
    left, right = 0, len(nums) - 1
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


def positions(nums, target):
    start = first(nums, target)
    end = last(nums, target)

    if start == -1:
        return [-1, -1]

    return [start, end]


def floor(nums, target):
    left, right = 0, len(nums) - 1
    result = None

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] <= target:
            result = nums[mid]
            left = mid + 1
        else:
            right = mid - 1

    return result


def ceiling(nums, target):
    left, right = 0, len(nums) - 1
    result = None

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] >= target:
            result = nums[mid]
            right = mid - 1
        else:
            left = mid + 1

    return result


def search_rotated(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
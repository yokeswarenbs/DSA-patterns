
# 1. Move Zeroes — LeetCode 283

nums = [0, 1, 0, 3, 12]

j = 0

for i in range(len(nums)):
    if nums[i] != 0:
        nums[i], nums[j] = nums[j], nums[i]
        j += 1

print(nums)


# 2. Remove Duplicates from Sorted Array — LeetCode 26

nums = [1, 1, 2, 2, 3, 4, 4, 5]

j = 0

for i in range(1, len(nums)):
    if nums[i] != nums[j]:
        j += 1
        nums[j] = nums[i]

print(j + 1)
print(nums[:j + 1])

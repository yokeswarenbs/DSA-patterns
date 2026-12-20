
# DAY 19 - DSA
# FIXED SIZE SLIDING WINDOW

nums = [9, 2, 6, 4, 8, 3, 7, 1, 5]
k = 3

# Initialize pointers
left = 0
right = k - 1

# Calculate initial window sum manually
window_sum = 0

for i in range(k):
    window_sum += nums[i]

max_sum = window_sum

# Slide the window
while right < len(nums) - 1:

    window_sum = window_sum - nums[left] + nums[right + 1]

    left += 1
    right += 1

    if window_sum > max_sum:
        max_sum = window_sum

print("Maximum Window Sum:", max_sum)

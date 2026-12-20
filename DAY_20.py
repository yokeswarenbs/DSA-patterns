# Day 20 - Variable Size Sliding Window

numbers = [2, 1, 5, 1, 3, 2]
target = 7

left = 0
current_sum = 0
min_length = float("inf")

for right in range(len(numbers)):

    current_sum += numbers[right]

    while current_sum >= target:

        min_length = min(
            min_length,
            right - left + 1
        )

        current_sum -= numbers[left]
        left += 1

print(min_length)
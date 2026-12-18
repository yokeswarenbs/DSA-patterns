# Challenge 1: Container With Most Water

heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

left = 0
right = len(heights) - 1
max_area = 0

while left < right:
    height = min(heights[left], heights[right])
    area = height * (right - left)

    if area > max_area:
        max_area = area

    if heights[left] < heights[right]:
        left += 1
    else:
        right -= 1

print("Maximum area:", max_area)


# Challenge 2: Container With Most Water

heights = [2, 3, 10, 5, 7, 8, 9]

left = 0
right = len(heights) - 1
max_area = 0

while left < right:
    height = min(heights[left], heights[right])
    area = height * (right - left)

    if area > max_area:
        max_area = area

    if heights[left] < heights[right]:
        left += 1
    else:
        right -= 1

print("Maximum area:", max_area)
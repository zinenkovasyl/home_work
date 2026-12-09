lengths = [10, 15, 20]
k = 5

left = 1
right = max(lengths) if lengths else 0
max_length = 0

while left <= right:
    mid = (left + right) // 2
    pieces = sum(length // mid for length in lengths)

    if pieces >= k:
        max_length = mid
        left = mid + 1
    else:
        right = mid - 1

print(max_length)
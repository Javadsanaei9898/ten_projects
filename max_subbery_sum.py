arr = [-2, 1, -3, 4, -1, 5, 1, -5, 4]

max_current = max_global = arr[0]

for i in range(1, len(arr)):
    max_current = max(arr[i], max_current + arr[i])
    if max_current > max_global:
        max_global = max_current

print("Maximum subarray sum:", max_global)

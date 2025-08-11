lst = [3, 1, 3, 2, 3, 2, 1, 3]
counts = []

for item in lst:
    updated = 0
    for i in range(len(counts)):
        if counts[i][0] == item:
            counts[i][1] = counts[i][1] + 1
            updated = 1
    if updated == 0:
        counts.append([item, 1])

max_count = 0
most_common = None

for pair in counts:
    if pair[1] > max_count:
        max_count = pair[1]
        most_common = pair[0]


print('most frequent element:', most_common)
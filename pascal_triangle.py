n = 5
triangle = []

for i in range(n):
    row = [1]
    if triangle:
        prev = triangle[-1]
        for j in range(1, len(prev)):
            row.append(prev[j - 1] + prev[j])
        row.append(1)
    triangle.append(row)

for r in triangle:
    print(r)

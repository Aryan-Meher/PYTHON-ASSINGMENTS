a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]

c = []

for i in range(len(a)):
    row = []
    for j in range(len(a[0])):
        row.append(a[i][j] + b[i][j])
    c.append(row)

print(c)
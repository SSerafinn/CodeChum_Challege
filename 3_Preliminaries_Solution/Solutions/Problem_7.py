n = int(input("Enter number of rows: "))

triangle = []
for i in range(n):
    row = [1]
    if i > 0:
        for j in range(1, i):
            row.append(triangle[i - 1][j - 1] + triangle[i - 1][j])
        row.append(1)
    triangle.append(row)

for row in triangle:
    for j in range(len(row)):
        if j < len(row) - 1:
            print(row[j], end=" ")
        else:
            print(row[j])
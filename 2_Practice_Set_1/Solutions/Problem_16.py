print("=== Problem 16: Matrix Transpose ===")
r, c = map(int, input("Enter rows and columns: ").split())

matrix = []
print("Enter matrix:")
for i in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)

# Transpose
transpose = []
for j in range(c):
    row = []
    for i in range(r):
        row.append(matrix[i][j])
    transpose.append(row)

# Print transpose
for row in transpose:
    print(" ".join(map(str, row)))
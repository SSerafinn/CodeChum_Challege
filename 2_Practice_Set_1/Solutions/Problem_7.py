print("=== Problem 7: Matrix Addition ===")
r, c = map(int, input("Enter rows and columns: ").split())

matrix1 = []
print("Enter first matrix:")
for i in range(r):
    row = list(map(int, input().split()))
    matrix1.append(row)

matrix2 = []
print("Enter second matrix:")
for i in range(r):
    row = list(map(int, input().split()))
    matrix2.append(row)

# Add matrices
result = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)

# Print result
for row in result:
    print(" ".join(map(str, row)))
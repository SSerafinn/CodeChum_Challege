n = int(input("Enter N: "))

# Create empty matrix
matrix = []
for i in range(n):
    row = [0] * n
    matrix.append(row)

# Fill spiral
top = 0
bottom = n - 1
left = 0
right = n - 1
num = 1

while top <= bottom and left <= right:
    # Fill top row
    for i in range(left, right + 1):
        matrix[top][i] = num
        num += 1
    top += 1
    
    # Fill right column
    for i in range(top, bottom + 1):
        matrix[i][right] = num
        num += 1
    right -= 1
    
    # Fill bottom row
    if top <= bottom:
        for i in range(right, left - 1, -1):
            matrix[bottom][i] = num
            num += 1
        bottom -= 1
    
    # Fill left column
    if left <= right:
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = num
            num += 1
        left += 1

# Print matrix
for row in matrix:
    print(" ".join(map(str, row)))

# Calculate border sum
border_sum = 0
for j in range(n):
    border_sum += matrix[0][j]  # Top row
    border_sum += matrix[n - 1][j]  # Bottom row

for i in range(1, n - 1):
    border_sum += matrix[i][0]  # Left column
    border_sum += matrix[i][n - 1]  # Right column

print(f"Border sum: {border_sum}")

# Calculate diagonal sum
diagonal_sum = 0
for i in range(n):
    diagonal_sum += matrix[i][i]  # Main diagonal
    if i != n - 1 - i:  # Avoid counting center twice
        diagonal_sum += matrix[i][n - 1 - i]  # Anti-diagonal

print(f"Diagonal sum: {diagonal_sum}")

# Center element
if n % 2 == 1:
    center = matrix[n // 2][n // 2]
    print(f"Center: {center}")
else:
    print("Center: None")
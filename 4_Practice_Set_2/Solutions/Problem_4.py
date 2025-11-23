n = int(input("Enter N: "))
matrix = []

print("Enter matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Calculate row sums
row_sums = []
for i in range(n):
    row_sum = sum(matrix[i])
    row_sums.append(row_sum)

# Calculate column sums
col_sums = []
for j in range(n):
    col_sum = 0
    for i in range(n):
        col_sum += matrix[i][j]
    col_sums.append(col_sum)

# Calculate diagonal sums
main_diag = 0
anti_diag = 0
for i in range(n):
    main_diag += matrix[i][i]
    anti_diag += matrix[i][n - 1 - i]

# Check if all sums are equal
magic_constant = row_sums[0]
is_magic = True

for s in row_sums:
    if s != magic_constant:
        is_magic = False
        break

for s in col_sums:
    if s != magic_constant:
        is_magic = False
        break

if main_diag != magic_constant or anti_diag != magic_constant:
    is_magic = False

if is_magic:
    print("Magic Square")
    print(f"Magic Constant: {magic_constant}")
    
    # Check if contains 1 to N²
    all_nums = []
    for row in matrix:
        all_nums.extend(row)
    
    all_nums.sort()
    expected = list(range(1, n * n + 1))
    
    if all_nums == expected:
        print("Contains 1 to N²: Yes")
    else:
        print("Contains 1 to N²: No")
else:
    print("Not a Magic Square")

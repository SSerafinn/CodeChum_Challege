n, k = map(int, input("Enter N and K: ").split())
print("Enter the matrix:")

matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

rounds = 0

while True:
    # Find collapsible blocks
    blocks = []
    for r in range(n - 1):
        for c in range(n - 1):
            block_sum = matrix[r][c] + matrix[r][c + 1] + matrix[r + 1][c] + matrix[r + 1][c + 1]
            if block_sum % k == 0:
                avg = block_sum // 4
                blocks.append((r, c, avg))
    
    if len(blocks) == 0:
        break
    
    # Create new matrix
    new_matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(matrix[i][j])
        new_matrix.append(row)
    
    # Track which cells are affected
    cell_avgs = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append([])
        cell_avgs.append(row)
    
    for r, c, avg in blocks:
        cell_avgs[r][c].append(avg)
        cell_avgs[r][c + 1].append(avg)
        cell_avgs[r + 1][c].append(avg)
        cell_avgs[r + 1][c + 1].append(avg)
    
    # Update cells
    changed = False
    for i in range(n):
        for j in range(n):
            if len(cell_avgs[i][j]) > 0:
                total = 0
                for val in cell_avgs[i][j]:
                    total += val
                new_val = total // len(cell_avgs[i][j])
                if new_val != matrix[i][j]:
                    changed = True
                new_matrix[i][j] = new_val
    
    if not changed:
        break
    
    matrix = new_matrix
    rounds += 1

print(f"Total rounds: {rounds}")
print("Final matrix:")
for row in matrix:
    for j in range(len(row)):
        if j < len(row) - 1:
            print(row[j], end=" ")
        else:
            print(row[j])
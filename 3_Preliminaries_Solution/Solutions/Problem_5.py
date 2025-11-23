r, c = map(int, input("Enter R and C: ").split())
print("Enter the grid:")

grid = []
for i in range(r):
    row = list(map(int, input().split()))
    grid.append(row)

# Dynamic programming table
dp = []
for i in range(r):
    row = [0] * c
    dp.append(row)

dp[0][0] = grid[0][0]

# Fill first row
for j in range(1, c):
    dp[0][j] = dp[0][j - 1] + grid[0][j]

# Fill first column
for i in range(1, r):
    dp[i][0] = dp[i - 1][0] + grid[i][0]

# Fill rest of table
for i in range(1, r):
    for j in range(1, c):
        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]

print(f"Maximum path sum: {dp[r - 1][c - 1]}")
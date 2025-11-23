n, m = map(int, input("Enter N and M: ").split())
grid = []

print("Enter grid:")
for i in range(n):
    row = list(map(int, input().split()))
    grid.append(row)

# Check if start or end is blocked
if grid[0][0] == 0 or grid[n - 1][m - 1] == 0:
    print("Valid paths: 0")
    print("Maximum path sum: 0")
else:
    # Count paths using DP
    path_count = []
    for i in range(n):
        row = [0] * m
        path_count.append(row)
    
    path_count[0][0] = 1
    
    # Fill first row
    for j in range(1, m):
        if grid[0][j] != 0:
            path_count[0][j] = path_count[0][j - 1]
    
    # Fill first column
    for i in range(1, n):
        if grid[i][0] != 0:
            path_count[i][0] = path_count[i - 1][0]
    
    # Fill rest of table
    for i in range(1, n):
        for j in range(1, m):
            if grid[i][j] != 0:
                path_count[i][j] = path_count[i - 1][j] + path_count[i][j - 1]
    
    total_paths = path_count[n - 1][m - 1]
    
    # Calculate maximum path sum using DP
    dp = []
    for i in range(n):
        row = [0] * m
        dp.append(row)
    
    dp[0][0] = grid[0][0]
    
    # Fill first row
    for j in range(1, m):
        if grid[0][j] != 0:
            dp[0][j] = dp[0][j - 1] + grid[0][j]
        else:
            dp[0][j] = 0
    
    # Fill first column
    for i in range(1, n):
        if grid[i][0] != 0:
            dp[i][0] = dp[i - 1][0] + grid[i][0]
        else:
            dp[i][0] = 0
    
    # Fill rest of table
    for i in range(1, n):
        for j in range(1, m):
            if grid[i][j] != 0:
                from_top = dp[i - 1][j] if dp[i - 1][j] > 0 else 0
                from_left = dp[i][j - 1] if dp[i][j - 1] > 0 else 0
                
                if from_top > 0 or from_left > 0:
                    dp[i][j] = max(from_top, from_left) + grid[i][j]
                else:
                    dp[i][j] = 0
    
    max_sum = dp[n - 1][m - 1]
    
    print(f"Valid paths: {total_paths}")
    print(f"Maximum path sum: {max_sum}")
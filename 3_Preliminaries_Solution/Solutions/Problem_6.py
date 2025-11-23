start_word = input("Enter startWord: ")
end_word = input("Enter endWord: ")
n = int(input("Enter number of transformations: "))

print("Enter transformations:")
transformations = []
for i in range(n):
    line = input().split()
    u = line[0]
    v = line[1]
    w = int(line[2])
    transformations.append((u, v, w))

total_cost = 0
possible = True

for i in range(len(start_word)):
    if start_word[i] == end_word[i]:
        continue
    
    # Find minimum cost using Floyd-Warshall-like approach
    chars = set()
    chars.add(start_word[i])
    chars.add(end_word[i])
    
    for u, v, w in transformations:
        chars.add(u)
        chars.add(v)
    
    char_list = list(chars)
    char_index = {}
    for idx, ch in enumerate(char_list):
        char_index[ch] = idx
    
    size = len(char_list)
    dist = []
    for x in range(size):
        row = [float('inf')] * size
        dist.append(row)
    
    for x in range(size):
        dist[x][x] = 0
    
    for u, v, w in transformations:
        if u in char_index and v in char_index:
            u_idx = char_index[u]
            v_idx = char_index[v]
            dist[u_idx][v_idx] = min(dist[u_idx][v_idx], w)
    
    # Floyd-Warshall
    for k in range(size):
        for x in range(size):
            for y in range(size):
                if dist[x][k] + dist[k][y] < dist[x][y]:
                    dist[x][y] = dist[x][k] + dist[k][y]
    
    start_idx = char_index[start_word[i]]
    end_idx = char_index[end_word[i]]
    
    if dist[start_idx][end_idx] == float('inf'):
        possible = False
        break
    
    total_cost += dist[start_idx][end_idx]

if possible:
    print(f"Minimal Transformation Cost: {total_cost}")
else:
    print("Minimal Transformation Cost: -1")
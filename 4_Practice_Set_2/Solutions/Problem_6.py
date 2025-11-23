n = int(input("Enter N: "))
arr = list(map(int, input("Enter array: ").split()))
m = int(input("Enter number of operations: "))

for _ in range(m):
    line = input("Enter operation (direction k): ").split()
    direction = line[0]
    k = int(line[1])
    
    k = k % n  # Handle k > n
    
    if direction == 'L':
        # Rotate left: move first k elements to end
        arr = arr[k:] + arr[:k]
    else:  # direction == 'R'
        # Rotate right: move last k elements to front
        arr = arr[-k:] + arr[:-k]

print("Final array:", " ".join(map(str, arr)))

# Find prime indices
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

message = ""
for i in range(len(arr)):
    if is_prime(i):
        message += chr(arr[i])

print(f"Hidden message: {message}")
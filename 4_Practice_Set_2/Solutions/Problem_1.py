n = int(input("Enter N: "))
arr = list(map(int, input("Enter array: ").split()))

swaps = 0

# For even indices, element should be > neighbors
# For odd indices, element should be < neighbors
for i in range(len(arr) - 1):
    if i % 2 == 0:  # Even index - should be greater than next
        if arr[i] < arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swaps += 1
    else:  # Odd index - should be less than next
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swaps += 1

print(f"Swaps needed: {swaps}")
print(" ".join(map(str, arr)))
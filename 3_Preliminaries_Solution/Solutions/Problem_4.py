n = int(input("Enter the number of signals: "))
signals = list(map(int, input("Enter the signals: ").split()))
key = int(input("Enter the key: "))

transformed = []

for i in range(n):
    if i % 2 == 0:  # Even index
        if signals[i] % 2 == 0:  # Even value
            transformed.append(signals[i] + key)
        else:  # Odd value
            transformed.append(signals[i] - key)
    else:  # Odd index
        if signals[i] % 3 == 0:  # Divisible by 3
            transformed.append(signals[i] ^ key)  # XOR
        else:
            transformed.append(signals[i])

count = 0
total = 0
for val in transformed:
    if val > 0:
        count += 1
        total += val

print("Transformed Signals:", end=" ")
for i in range(len(transformed)):
    if i < len(transformed) - 1:
        print(transformed[i], end=" ")
    else:
        print(transformed[i])

print(f"Valid Signals Count: {count}")
print(f"Sum of Valid Signals: {total}")
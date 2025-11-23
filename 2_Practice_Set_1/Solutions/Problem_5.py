print("=== Problem 5: Array Statistics Calculator ===")
n = int(input("Enter n: "))
numbers = list(map(int, input("Enter numbers: ").split()))

total = sum(numbers)
average = total / n
maximum = max(numbers)
minimum = min(numbers)

print(f"Sum: {total}")
print(f"Average: {average:.2f}")
print(f"Maximum: {maximum}")
print(f"Minimum: {minimum}")
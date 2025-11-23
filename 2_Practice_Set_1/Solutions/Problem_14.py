print("=== Problem 14: Fibonacci Sequence Generator ===")
n = int(input("Enter n: "))

fib = []
a, b = 0, 1

for i in range(n):
    fib.append(a)
    a, b = b, a + b

print("Sequence:", " ".join(map(str, fib)))
print(f"Sum: {sum(fib)}")
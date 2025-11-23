print("=== Problem 10: Prime Number Checker ===")
n = int(input("Enter number: "))

if n <= 1:
    print("Not Prime")

is_prime = True
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        is_prime = False
        break

if is_prime:
    print("Prime")
else:
    print("Not Prime")
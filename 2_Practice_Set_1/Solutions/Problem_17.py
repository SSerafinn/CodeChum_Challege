print("=== Problem 17: Power Calculator ===")
base = int(input("Enter base: "))
exponent = int(input("Enter exponent: "))

# Using loop
loop_result = 1
for i in range(exponent):
    loop_result *= base

# Using math function
math_result = base ** exponent

print(f"Loop result: {loop_result}")
print(f"Math function result: {math_result:.2f}")

if loop_result == math_result:
    print("Match")
else:
    print("No Match")
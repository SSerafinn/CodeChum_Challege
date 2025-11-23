print("=== Problem 12: Assignment Operators Practice ===")
n = int(input("Enter initial value: "))
add_val = int(input("Value to add: "))
sub_val = int(input("Value to subtract: "))
mul_val = int(input("Value to multiply: "))
div_val = int(input("Value to divide: "))
mod_val = int(input("Value to modulo: "))

n += add_val
print(f"After +=: {n}")

n -= sub_val
print(f"After -=: {n}")

n *= mul_val
print(f"After *=: {n}")

n //= div_val
print(f"After /=: {n}")

n %= mod_val
print(f"After %=: {n}")
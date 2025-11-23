print("=== Problem 15: Grade Distribution System ===")
n = int(input("Enter number of students: "))
grades = list(map(int, input("Enter grades: ").split()))

a_count = 0
b_count = 0
c_count = 0
d_count = 0
f_count = 0

for grade in grades:
    if grade >= 90:
        a_count += 1
    elif grade >= 80:
        b_count += 1
    elif grade >= 70:
        c_count += 1
    elif grade >= 60:
        d_count += 1
    else:
        f_count += 1

print(f"A: {a_count}")
print(f"B: {b_count}")
print(f"C: {c_count}")
print(f"D: {d_count}")
print(f"F: {f_count}")
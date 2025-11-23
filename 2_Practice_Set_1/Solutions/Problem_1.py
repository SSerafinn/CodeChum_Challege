print("=== Problem 1: Student Grade Calculator ===")
score1 = int(input("Enter score 1: "))
score2 = int(input("Enter score 2: "))
score3 = int(input("Enter score 3: "))

average = (score1 + score2 + score3) / 3

print(f"Average: {average:.2f}")

if average >= 75:
    print("Result: Passed")
else:
    print("Result: Failed")
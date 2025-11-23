print("=== Problem 20: Student Record System ===")
n = int(input("Enter number of students: "))

students = []
total_class_average = 0

for i in range(n):
    line = input("Enter student (name score1 score2 score3): ").split()
    name = line[0]
    score1 = int(line[1])
    score2 = int(line[2])
    score3 = int(line[3])
    
    average = (score1 + score2 + score3) / 3
    students.append((name, average))
    total_class_average += average

# Print each student's average
for name, average in students:
    print(f"{name}: {average:.2f}")

# Print class average
class_avg = total_class_average / n
print(f"Class Average: {class_avg:.2f}")
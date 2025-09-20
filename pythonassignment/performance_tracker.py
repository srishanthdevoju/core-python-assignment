def calculate_averages(students):
    return {name: round(sum(marks)/len(marks), 2) for name, marks in students.items()}
def find_top_performer(averages):
    return max(averages, key=averages.get)
students = {}
n = int(input("Enter number of students:"))
for _ in range(n):
    name = input("Enter student name:")
    marks = list(map(int, input(f"Enter marks of {name} (space separated): ").split()))
    students[name] = marks
averages = calculate_averages(students)
print("Average Marks:", averages)
print("Top Performer:", find_top_performer(averages))

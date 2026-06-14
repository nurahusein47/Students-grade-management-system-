# Create an empty list to store all student records
students = []

# Ask user how many students they want to enter
n = int(input("Enter number of students: "))

# Loop runs once for each student
for i in range(n):

    print("\n==============================")
    print("Student", i + 1)
    print("==============================")

    # ---------------- INPUT SECTION ---------------- #
    name = input("Enter student name: ")

    math = float(input("Enter Math mark: "))
    physics = float(input("Enter Physics mark: "))
    chemistry = float(input("Enter Chemistry mark: "))
    biology = float(input("Enter Biology mark: "))
    english = float(input("Enter English mark: "))

    # ---------------- CALCULATION SECTION ---------------- #
    average = (math + physics + chemistry + biology + english) / 5

    # ---------------- GRADE SYSTEM ---------------- #
    if average >= 90:
        grade = "A+"
    elif average >= 85:
        grade = "A"
    elif average >= 80:
        grade = "A-"
    elif average >= 75:
        grade = "B+"
    elif average >= 70:
        grade = "B"
    elif average >= 65:
        grade = "B-"
    elif average >= 60:
        grade = "C+"
    elif average >= 50:
        grade = "C"
    elif average >= 45:
        grade = "C-"
    elif average >= 40:
        grade = "D"
    else:
        grade = "F"

    # ---------------- DATA STORAGE ---------------- #
    students.append({
        "name": name,
        "average": average,
        "grade": grade
    })

# ---------------- OUTPUT SECTION ---------------- #
print("\n==============================================")
print("           STUDENT FINAL REPORT")
print("==============================================\n")

for s in students:
    print(f"Name    : {s['name']}")
    print(f"Average : {s['average']:.2f}")
    print(f"Grade   : {s['grade']}")
    print("----------------------------------------------")

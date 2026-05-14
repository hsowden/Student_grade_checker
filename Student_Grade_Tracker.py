# Student Grade Tracker


#Add students
def add_student(name):
    return {"name": name, "grades": []}



#Add grades
def add_grade(student, grade):
    student["grades"].append(grade)


#Calculate average
def calculate_average(student):
    if len(student["grades"]) == 0:
        return 0
    return sum(student["grades"]) / len(student["grades"])


#Find highest/lowest grade
def find_highest_grade(student):
    if len(student["grades"]) == 0:
        return None
    return max(student["grades"])

#Convert number grade to letter grade
def convert_to_letter_grade(grade):
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 70:
        return "C"
    elif grade >= 60:
        return "D"
    else:
        return "F"

#Save grades to a file
def save_grades(students, filename):
    with open(filename, "w") as file:
        for student in students:
            grades_str = ",".join(str(grade) for grade in student["grades"])
            file.write(f"{student['name']}:{grades_str}\n")


#Load grades from a file
def load_grades(filename):
    students = []
    with open(filename
, "r") as file:
        for line in file:
            name, grades_str = line.strip().split(":")
            grades = [int(grade) for grade in grades_str.split(",") if grade]
            students.append({"name": name, "grades": grades})
    return students

def main():
    students = []
    while True:
        print("1. Add student")
        print("2. Add grade")
        print("3. Calculate average")
        print("4. Find highest grade")
        print("5. Convert to letter grade")
        print("6. Save grades")
        print("7. Load grades")
        print("8. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            name = input("Enter student name: ")
            students.append(add_student(name))
        elif choice == "2":
            name = input("Enter student name: ")
            grade = int(input("Enter grade: "))
            student = next((s for s in students if s["name"] == name), None)
            if student:
                add_grade(student, grade)
            else:
                print("Student not found")
        elif choice == "3":
            name = input("Enter student name: ")
            student = next((s for s in students if s["name"] == name), None)
            if student:
                average = calculate_average(student)
                print(f"Average grade for {name}: {average}")
            else:
                print("Student not found")
        elif choice == "4":
            name = input("Enter student name: ")
            student = next((s for s in students if s["name"] == name), None)
            if student:
                highest_grade = find_highest_grade(student)
                print(f"Highest grade for {name}: {highest_grade}")
            else:
                print("Student not found")
        elif choice == "5":
            grade = int(input("Enter numeric grade: "))
            letter_grade = convert_to_letter_grade(grade)
            print(f"Letter grade: {letter_grade}")
        elif choice == "6":
            filename = input("Enter filename to save grades: ")
            save_grades(students, filename)
        elif choice == "7":
            filename = input("Enter filename to load grades: ")
            students = load_grades(filename)
        elif choice == "8":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
1
# This is a program that manages student grades. 

# Answer to question 1
students = ["Alice", "Ben", "Chloe", "David"]

for student in students:
    print(student)
    
    
    
# Answer to question 2
student_grade = input("Enter a student's grade (type 'done' to finish): ").lower()

while student_grade != 'done':
        print(f"The student's grade has been recorded: {student_grade}")
        student_grade = input("Enter another student's grade (type 'done' to finish): ").lower()
else:
    print("Grades entry has been completed.")

    
# Answer to question 3
while True:
    student_grade = input("Enter a student's grade (type 'done' to finish): ").lower()
    if student_grade == 'done':
        break
    student_grade = int(student_grade)
    if student_grade < 0 or student_grade > 100:
        print("Invalid grade. Please enter a grade between 0 and 100.")
        continue
    print(f"The student's grade has been recorded: {student_grade}")
print("Grades entry has been completed.")
    
    

    
    
    
# Answer to question 4
classes = [["Alice", "Ben"],["Chloe", "David"]]

for classroom in classes:
     for student in classroom:
         print(student)
         
         
         
         
         
         
# inspo
while True:
    print("Welcome to the Student Grades Management System!")
    print("Please select an option:")
    print("1. View student names")
    print("2. Enter student grades")
    print("3. View all grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        # Answer to question 1
        students = ["Alice", "Ben", "Chloe", "David"]
        for student in students:
            print(student)

    elif choice == '2':
        # Answer to question 2
        grades = input("Enter a student's grade (type 'done' to finish): ").lower()
        while grades != 'done':
            print(f"Grades recorded: {grades}")
            grades = input("Enter another student's grade (type 'done' to finish): ").lower()
        else:
            print("Grades entry completed.")

    elif choice == '3':
        # Answer to question 3
        # This section can be implemented to view all grades if needed.
        pass

    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")